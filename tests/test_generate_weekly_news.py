import contextlib
import datetime
import importlib
import io
import json
import os
import sys
import tempfile
import types
from urllib.parse import parse_qs, urlparse
import unittest
from unittest import mock


feedparser_stub = types.ModuleType("feedparser")
feedparser_stub.parse = mock.Mock()
openai_stub = types.ModuleType("openai")
openai_stub.OpenAI = mock.Mock()
with mock.patch.dict(sys.modules, {"feedparser": feedparser_stub, "openai": openai_stub}):
    news = importlib.import_module("scripts.generate_weekly_news")


class GeneratePostTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_dir = os.getcwd()
        os.chdir(self.temp_dir.name)
        self.start = datetime.date(2026, 11, 2)
        self.end = datetime.date(2026, 11, 8)
        self.filepath = "content/posts/azure-weekly-2026-11-02.md"
        self.addCleanup(self.restore_directory)

    def restore_directory(self):
        os.chdir(self.original_dir)
        self.temp_dir.cleanup()

    def create_existing_post(self, contents="既存の記事"):
        os.makedirs(os.path.dirname(self.filepath), exist_ok=True)
        with open(self.filepath, "w", encoding="utf-8") as post:
            post.write(contents)

    def test_empty_week_does_not_overwrite_existing_post_on_regeneration(self):
        self.create_existing_post()
        output = io.StringIO()
        with (
            mock.patch.object(news, "fetch_entries", return_value=[]),
            contextlib.redirect_stdout(output),
        ):
            news.generate_post(self.start, self.end, "token", overwrite=True)

        with open(self.filepath, encoding="utf-8") as post:
            self.assertEqual(post.read(), "既存の記事")
        self.assertIn("再生成スキップ（対象期間のニュースなし）", output.getvalue())

    def test_ai_failure_does_not_overwrite_existing_post_on_regeneration(self):
        self.create_existing_post()
        entry = {
            "title": "Azure update",
            "link": "https://example.test/update",
            "summary": "English summary",
            "published": "2026-11-03",
        }
        output = io.StringIO()
        with (
            mock.patch.object(news, "fetch_entries", return_value=[entry]),
            mock.patch.object(news, "generate_with_ai", side_effect=RuntimeError("connection refused")),
            contextlib.redirect_stdout(output),
        ):
            news.generate_post(self.start, self.end, "token", overwrite=True)

        with open(self.filepath, encoding="utf-8") as post:
            self.assertEqual(post.read(), "既存の記事")
        self.assertIn("RuntimeError: connection refused", output.getvalue())
        self.assertIn("再生成スキップ（AI生成失敗）", output.getvalue())

    def test_normal_run_skips_links_already_in_existing_articles(self):
        os.makedirs("content/posts", exist_ok=True)
        with open("content/posts/older.md", "w", encoding="utf-8") as post:
            post.write("[Existing](https://azure.microsoft.com/en-us/updates?id=42)")
        entry = {
            "source": "updates",
            "title": "Already published",
            "link": "https://azure.microsoft.com/ja-jp/updates/?id=42&source=rss",
            "summary": "Summary",
            "published": "2026-11-20",
            "status": "",
            "tags": [],
        }
        with (
            mock.patch.object(news, "fetch_blog_entries", return_value=[]),
            mock.patch.object(news, "fetch_updates_rss_entries", return_value=[entry]),
            mock.patch.object(news, "generate_article_body") as generate,
        ):
            news.generate_normal_post(datetime.date(2026, 11, 29), "token")

        generate.assert_not_called()
        self.assertFalse(os.path.exists(self.filepath))

    def test_normal_run_fails_when_news_sources_cannot_be_fetched(self):
        with tempfile.TemporaryDirectory() as working_dir:
            original_dir = os.getcwd()
            os.chdir(working_dir)
            self.addCleanup(lambda: os.chdir(original_dir))
            entry = {
                "source": "blog",
                "title": "New",
                "link": "https://example.test/new",
                "summary": "Summary",
                "published": "2026-11-20",
                "status": "",
                "tags": [],
            }
            with (
                mock.patch.dict(os.environ, {"AZURE_OPENAI_ENDPOINT": "https://example.cognitiveservices.azure.com/"}),
                mock.patch.object(news, "create_token_provider", return_value=lambda: "token"),
                mock.patch.object(news, "get_week_range", return_value=(self.start, self.end)),
                mock.patch.object(news, "fetch_blog_entries", return_value=[entry]),
                mock.patch.object(news, "fetch_updates_rss_entries", return_value=[]),
                mock.patch.object(news, "generate_article_body", side_effect=RuntimeError("AI unavailable")),
                self.assertRaises(SystemExit) as raised,
            ):
                news.main()
            self.assertEqual(raised.exception.code, 1)
            self.assertFalse(os.path.exists(self.filepath))

    def test_normal_run_fails_when_a_feed_fetch_fails_without_creating_post(self):
        with tempfile.TemporaryDirectory() as working_dir:
            original_dir = os.getcwd()
            os.chdir(working_dir)
            self.addCleanup(lambda: os.chdir(original_dir))
            with (
                mock.patch.dict(os.environ, {"AZURE_OPENAI_ENDPOINT": "https://example.cognitiveservices.azure.com/"}),
                mock.patch.object(news, "create_token_provider", return_value=lambda: "token"),
                mock.patch.object(news, "get_week_range", return_value=(self.start, self.end)),
                mock.patch.object(news, "fetch_blog_entries", side_effect=RuntimeError("feed down")),
                mock.patch.object(news, "fetch_updates_rss_entries", return_value=[]),
                self.assertRaises(SystemExit) as raised,
            ):
                news.main()
            self.assertEqual(raised.exception.code, 1)
            self.assertFalse(os.path.exists(self.filepath))

    def test_regeneration_preserves_existing_post_when_sources_fail(self):
        self.create_existing_post()
        output = io.StringIO()
        with (
            mock.patch.object(
                news,
                "fetch_entries",
                side_effect=RuntimeError("Azure Updates unavailable"),
            ),
            contextlib.redirect_stdout(output),
        ):
            news.generate_post(self.start, self.end, "token", overwrite=True)

        with open(self.filepath, encoding="utf-8") as post:
            self.assertEqual(post.read(), "既存の記事")
        self.assertIn("再生成スキップ（ニュース取得失敗）", output.getvalue())

    def test_successful_regeneration_preserves_existing_publish_date(self):
        self.create_existing_post("---\ndate: 2026-11-09\ndraft: false\n---\n古い本文")
        entry = {
            "title": "Azure update",
            "link": "https://example.test/update",
            "summary": "Summary",
            "published": "2026-11-03",
        }
        with (
            mock.patch.object(news, "fetch_entries", return_value=[entry]),
            mock.patch.object(news, "generate_with_ai", return_value="新しい本文"),
        ):
            news.generate_post(self.start, self.end, "token", overwrite=True)

        with open(self.filepath, encoding="utf-8") as post:
            contents = post.read()
        self.assertIn("date: 2026-11-09", contents)
        self.assertIn("新しい本文", contents)


class WeekRangeTests(unittest.TestCase):
    def test_recent_week_ranges_include_only_complete_weeks_in_the_last_90_days(self):
        ranges = news.get_recent_week_ranges(datetime.date(2026, 11, 29))

        self.assertEqual(len(ranges), 12)
        self.assertEqual(
            ranges[0],
            (datetime.date(2026, 8, 31), datetime.date(2026, 9, 6)),
        )
        self.assertEqual(
            ranges[-1],
            (datetime.date(2026, 11, 16), datetime.date(2026, 11, 22)),
        )

    def test_normalize_url_removes_locale_slash_query_and_fragment(self):
        self.assertEqual(
            news.normalize_url(
                "HTTPS://Azure.Microsoft.COM/ja-jp/blog/announcement/"
                "?utm_source=rss#details"
            ),
            "https://azure.microsoft.com/blog/announcement",
        )
        self.assertEqual(
            news.normalize_url(
                "https://azure.microsoft.com/en-us/updates/?id=123&source=rss#top"
            ),
            "https://azure.microsoft.com/updates?id=123",
        )

    def test_filter_unpublished_entries_enforces_date_window_and_normalized_links(self):
        entries = [
            {
                "title": "Already linked",
                "link": "https://azure.microsoft.com/ja-jp/blog/existing/?utm=1",
                "published": "2026-11-20",
            },
            {
                "title": "Too old",
                "link": "https://azure.microsoft.com/blog/old",
                "published": "2026-10-29",
            },
            {
                "title": "New",
                "link": "https://azure.microsoft.com/en-us/blog/new/",
                "published": "2026-10-30",
            },
        ]
        result = news.filter_unpublished_entries(
            entries,
            {"https://azure.microsoft.com/blog/existing"},
            datetime.date(2026, 10, 30),
            datetime.date(2026, 11, 29),
        )

        self.assertEqual([entry["title"] for entry in result], ["New"])

    def test_extract_posted_links_normalizes_urls_in_post_markdown(self):
        with tempfile.TemporaryDirectory() as working_dir:
            posts_dir = os.path.join(working_dir, "content", "posts")
            os.makedirs(posts_dir, exist_ok=True)
            with open(os.path.join(posts_dir, "links.md"), "w", encoding="utf-8") as post:
                post.write(
                    "[Blog](HTTPS://Azure.Microsoft.COM/en-us/blog/existing/?utm=1#top)\n"
                    "[Update](https://azure.microsoft.com/ja-jp/updates/?id=42&source=rss)"
                )

            self.assertEqual(
                news.extract_posted_links(posts_dir),
                {
                    "https://azure.microsoft.com/blog/existing",
                    "https://azure.microsoft.com/updates?id=42",
                },
            )


class ModelRequestTests(unittest.TestCase):
    def test_uses_azure_openai_endpoint_deployment_and_reasoning_params(self):
        completion = types.SimpleNamespace(
            choices=[types.SimpleNamespace(
                finish_reason="stop",
                message=types.SimpleNamespace(content="日本語"),
            )]
        )
        client = mock.Mock()
        client.chat.completions.create.return_value = completion
        entries = [
            {
                "title": f"News {index}",
                "link": f"https://example.test/{index}",
                "summary": "Summary",
                "published": "2026-11-03",
            }
            for index in range(35)
        ]

        with (
            mock.patch.dict(os.environ, {"AZURE_OPENAI_ENDPOINT": "https://example.cognitiveservices.azure.com/"}),
            mock.patch.object(news, "OpenAI", return_value=client) as openai_client,
        ):
            result = news.generate_with_ai(
                entries,
                datetime.date(2026, 11, 2),
                datetime.date(2026, 11, 8),
                "token",
            )

        openai_client.assert_called_once_with(
            base_url="https://example.cognitiveservices.azure.com/openai/v1/",
            api_key="token",
        )
        request = client.chat.completions.create.call_args.kwargs
        self.assertEqual(request["model"], "gpt-6-luna")
        self.assertEqual(request["max_completion_tokens"], news.MAX_OUTPUT_TOKENS)
        self.assertEqual(request["reasoning_effort"], "low")
        self.assertNotIn("max_tokens", request)
        self.assertNotIn("temperature", request)
        prompt = request["messages"][0]["content"]
        self.assertEqual(prompt.count("- [News "), 20)
        self.assertEqual(result, "日本語")

    def test_other_updates_are_translated_and_listed_after_twenty_summaries(self):
        entries = [
            {
                "source": "updates" if index % 2 else "blog",
                "title": f"English update {index}",
                "link": f"https://example.test/{index}",
                "summary": "English description",
                "published": f"2026-11-{20 + index % 9:02d}",
                "status": "Launched" if index == 0 else "",
                "tags": ["Retirements"] if index == 1 else [],
            }
            for index in range(25)
        ]
        with (
            mock.patch.object(news, "generate_with_ai", return_value="## Highlights\n- 要約") as summarize,
            mock.patch.object(
                news,
                "translate_titles_with_ai",
                side_effect=lambda batch, _token: [f"日本語タイトル {i}" for i, _ in enumerate(batch)],
            ) as translate,
        ):
            body = news.generate_article_body(
                entries,
                datetime.date(2026, 11, 23),
                datetime.date(2026, 11, 29),
                "token",
            )

        summarized = summarize.call_args.args[0]
        untranslated = translate.call_args.args[0]
        self.assertEqual(len(summarized), 20)
        self.assertEqual(len(untranslated), 5)
        self.assertIn("## その他の更新", body)
        self.assertEqual(body.count("日本語タイトル"), 5)
        self.assertNotIn("English update 24", body)
        self.assertEqual(
            {entry["link"] for entry in untranslated},
            {entry["link"] for entry in entries} - {entry["link"] for entry in summarized},
        )
        for entry in untranslated:
            self.assertIn(entry["link"], body)

class AzureFeedTests(unittest.TestCase):
    @staticmethod
    def http_response(body):
        response = mock.MagicMock()
        response.__enter__.return_value.read.return_value = body
        return response

    def test_updates_api_paginates_and_normalizes_in_range_items(self):
        start = datetime.date(2026, 9, 7)
        end = datetime.date(2026, 9, 13)
        first_items = [
            {
                "id": index,
                "title": f"Update {index}",
                "description": "<p>HTML &amp; text</p>",
                "created": "2026-09-08T10:00:00Z",
                "status": "Launched" if index == 0 else "In preview",
                "tags": ["Retirements"] if index == 0 else [],
            }
            for index in range(100)
        ]
        final_items = [
            {
                "id": index,
                "title": f"Update {index}",
                "description": "<div>Second page</div>",
                "created": "2026-09-12T23:59:00Z",
                "status": "In preview",
                "tags": [],
            }
            for index in range(100, 175)
        ]
        pages = [first_items, final_items]
        with mock.patch.object(
            news,
            "urlopen",
            side_effect=[
                self.http_response(json.dumps({"value": items}).encode())
                for items in pages
            ],
        ) as request:
            entries = news.fetch_updates_entries(start, end)

        self.assertEqual(len(entries), 175)
        self.assertEqual(entries[0]["link"], "https://azure.microsoft.com/updates?id=0")
        self.assertEqual(entries[0]["summary"], "HTML & text")
        self.assertEqual(entries[0]["source"], "updates")
        self.assertEqual(entries[-1]["published"], "2026-09-12")
        self.assertEqual(request.call_count, 2)
        first_params = parse_qs(urlparse(request.call_args_list[0].args[0]).query)
        second_params = parse_qs(urlparse(request.call_args_list[1].args[0]).query)
        self.assertEqual(first_params["$top"], ["100"])
        self.assertEqual(first_params["$skip"], ["0"])
        self.assertEqual(first_params["$orderby"], ["created desc"])
        self.assertEqual(second_params["$skip"], ["100"])
        params = first_params
        self.assertIn("created ge 2026-09-07T00:00:00Z", params["$filter"][0])
        self.assertIn("created lt 2026-09-14T00:00:00Z", params["$filter"][0])

    def test_updates_rss_only_returns_recent_in_range_entries(self):
        rss_entries = [
            {
                "published_parsed": (2026, 11, 28, 0, 0, 0),
                "title": "Newest preview",
                "link": "https://azure.microsoft.com/en-us/updates?id=123",
                "summary": "<p>Recent description</p>",
                "tags": [{"term": "In preview"}, {"term": "Networking"}],
            },
            {
                "published_parsed": (2026, 11, 25, 0, 0, 0),
                "title": "Older GA",
                "link": "https://azure.microsoft.com/en-us/updates?id=124",
                "summary": "Launched update",
                "tags": [{"term": "Launched"}, {"term": "Compute"}],
            },
            {
                "published_parsed": (2026, 11, 24, 0, 0, 0),
                "title": "Older retirement",
                "link": "https://azure.microsoft.com/en-us/updates?id=125",
                "summary": "Retirement update",
                "tags": [{"term": "In development"}, {"term": "Retirements"}],
            },
            {
                "published_parsed": (2026, 10, 1, 0, 0, 0),
                "title": "Old update",
                "link": "https://azure.microsoft.com/updates?id=456",
                "summary": "Old description",
            },
        ]
        with (
            mock.patch.object(news, "read_url_with_retry", return_value=b"feed"),
            mock.patch.object(
                news.feedparser,
                "parse",
                return_value=types.SimpleNamespace(entries=rss_entries),
            ),
        ):
            entries = news.fetch_updates_rss_entries(
                datetime.date(2026, 10, 30),
                datetime.date(2026, 11, 29),
            )

        self.assertEqual(len(entries), 3)
        self.assertEqual(entries[0]["link"], "https://azure.microsoft.com/updates?id=123")
        self.assertEqual(entries[0]["summary"], "Recent description")
        self.assertEqual(entries[0]["status"], "In preview")
        self.assertEqual(entries[0]["tags"], ["In preview", "Networking"])
        self.assertEqual(entries[1]["status"], "Launched")
        self.assertEqual(entries[1]["tags"], ["Launched", "Compute"])
        self.assertEqual(entries[2]["status"], "In development")
        self.assertEqual(entries[2]["tags"], ["In development", "Retirements"])

        selected = news.select_ai_entries(entries, limit=2)
        self.assertEqual(
            {entry["title"] for entry in selected},
            {"Older GA", "Older retirement"},
        )

    def test_http_request_retries_transient_error_then_succeeds(self):
        response = self.http_response(b"ok")
        with (
            mock.patch.object(
                news,
                "urlopen",
                side_effect=[OSError("temporary network error"), response],
            ) as request,
            mock.patch.object(news.time, "sleep") as sleep,
        ):
            result = news.read_url_with_retry("https://example.test")

        self.assertEqual(result, b"ok")
        self.assertEqual(request.call_count, 2)
        sleep.assert_called_once_with(1)

    def test_http_request_failure_after_retries_raises_with_url_and_cause(self):
        with (
            mock.patch.object(
                news,
                "urlopen",
                side_effect=OSError("connection reset"),
            ) as request,
            mock.patch.object(news.time, "sleep"),
            self.assertRaisesRegex(RuntimeError, "connection reset"),
        ):
            news.read_url_with_retry("https://example.test")

        self.assertEqual(request.call_count, news.HTTP_RETRIES)

    def test_blog_paginates_until_a_page_contains_older_articles(self):
        start = datetime.date(2026, 9, 7)
        end = datetime.date(2026, 9, 13)
        pages = [
            types.SimpleNamespace(entries=[
                {
                    "published_parsed": (2026, 9, 10, 0, 0, 0),
                    "title": "In range",
                    "link": "https://example.test/1",
                    "summary": "<p>Blog description</p>",
                },
                {
                    "published_parsed": (2026, 9, 8, 0, 0, 0),
                    "title": "Also in range",
                    "link": "https://example.test/2",
                    "summary": "Summary",
                },
            ]),
            types.SimpleNamespace(entries=[
                {
                    "published_parsed": (2026, 9, 7, 0, 0, 0),
                    "title": "Boundary",
                    "link": "https://example.test/3",
                    "summary": "Summary",
                },
                {
                    "published_parsed": (2026, 9, 6, 0, 0, 0),
                    "title": "Older",
                    "link": "https://example.test/4",
                    "summary": "Summary",
                },
            ]),
            types.SimpleNamespace(entries=[]),
        ]
        with (
            mock.patch.object(news, "urlopen", side_effect=[
                self.http_response(b"page 1"),
                self.http_response(b"page 2"),
            ]) as request,
            mock.patch.object(news.feedparser, "parse", side_effect=pages),
        ):
            entries = news.fetch_blog_entries(start, end)

        self.assertEqual([entry["title"] for entry in entries], [
            "In range",
            "Also in range",
            "Boundary",
        ])
        self.assertEqual(entries[0]["summary"], "Blog description")
        self.assertEqual(request.call_count, 2)
        self.assertTrue(request.call_args_list[1].args[0].endswith("?paged=2"))

    def test_ai_selection_prioritizes_ga_and_retirement_and_balances_sources(self):
        entries = []
        for source in ("blog", "updates"):
            for index in range(20):
                entries.append({
                    "source": source,
                    "title": f"{source} {index}",
                    "link": f"https://example.test/{source}/{index}",
                    "summary": "Summary",
                    "published": (
                        datetime.date(2026, 9, 1) + datetime.timedelta(days=index)
                    ).isoformat(),
                    "status": "Launched" if source == "updates" and index == 0 else "",
                    "tags": ["Retirements"] if source == "updates" and index == 1 else [],
                })

        selected = news.select_ai_entries(entries, limit=30)
        titles = {entry["title"] for entry in selected}
        sources = {entry["source"] for entry in selected}

        self.assertEqual(len(selected), 30)
        self.assertEqual(sources, {"blog", "updates"})
        self.assertIn("updates 0", titles)
        self.assertIn("updates 1", titles)


class AzureOpenAIResponseTests(unittest.TestCase):
    def call_complete(self, response):
        client = mock.Mock()
        client.chat.completions.create.return_value = response
        with mock.patch.dict(os.environ, {"AZURE_OPENAI_ENDPOINT": "https://example.cognitiveservices.azure.com/"}):
            return news.complete(client, "prompt")

    def test_text_response_is_rejected(self):
        # 終了済みのエンドポイントは 200 "OK" を返し、SDK が文字列を返す
        with self.assertRaises(ValueError):
            self.call_complete("OK")

    def test_length_finish_reason_is_rejected(self):
        response = types.SimpleNamespace(choices=[types.SimpleNamespace(
            finish_reason="length",
            message=types.SimpleNamespace(content=""),
        )])
        with self.assertRaises(ValueError):
            self.call_complete(response)

    def test_deployment_can_be_overridden_by_environment(self):
        client = mock.Mock()
        client.chat.completions.create.return_value = types.SimpleNamespace(choices=[
            types.SimpleNamespace(finish_reason="stop", message=types.SimpleNamespace(content="ok"))
        ])
        env = {"AZURE_OPENAI_ENDPOINT": "https://example.test", "AZURE_OPENAI_DEPLOYMENT": "custom"}
        with mock.patch.dict(os.environ, env):
            self.assertEqual(news.complete(client, "prompt"), "ok")
        self.assertEqual(client.chat.completions.create.call_args.kwargs["model"], "custom")

    def test_main_fails_without_endpoint(self):
        with (
            mock.patch.dict(os.environ, {}, clear=True),
            mock.patch.object(news, "generate_normal_post") as generate,
            self.assertRaises(SystemExit) as raised,
        ):
            news.main()
        self.assertEqual(raised.exception.code, 1)
        generate.assert_not_called()


class StripLeadingH1Tests(unittest.TestCase):
    def test_leading_h1_is_removed(self):
        self.assertEqual(news.strip_leading_h1("# タイトル\n\n## 今週のハイライト\n- a"), "## 今週のハイライト\n- a")

    def test_h2_is_kept(self):
        self.assertEqual(news.strip_leading_h1("## 今週のハイライト"), "## 今週のハイライト")


if __name__ == "__main__":
    unittest.main()
