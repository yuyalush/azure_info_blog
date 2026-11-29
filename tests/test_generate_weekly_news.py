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

    def test_normal_run_skips_existing_post_without_fetching_feeds(self):
        self.create_existing_post()
        with (
            mock.patch.object(news, "fetch_entries") as fetch_entries,
        ):
            news.generate_post(self.start, self.end, "token")

        fetch_entries.assert_not_called()
        with open(self.filepath, encoding="utf-8") as post:
            self.assertEqual(post.read(), "既存の記事")

    def test_normal_run_fails_when_news_sources_cannot_be_fetched(self):
        with (
            mock.patch.object(
                news,
                "fetch_entries",
                side_effect=RuntimeError("Azure Updates unavailable"),
            ),
            self.assertRaisesRegex(RuntimeError, "Azure Updates unavailable"),
        ):
            news.generate_post(self.start, self.end, "token")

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


class ModelRequestTests(unittest.TestCase):
    def test_uses_github_models_endpoint_model_and_output_limit(self):
        completion = types.SimpleNamespace(
            choices=[types.SimpleNamespace(message=types.SimpleNamespace(content="日本語"))]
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

        with mock.patch.object(news, "OpenAI", return_value=client) as openai_client:
            result = news.generate_with_ai(
                entries,
                datetime.date(2026, 11, 2),
                datetime.date(2026, 11, 8),
                "token",
            )

        openai_client.assert_called_once_with(
            base_url="https://models.github.ai/inference",
            api_key="token",
        )
        request = client.chat.completions.create.call_args.kwargs
        self.assertEqual(request["model"], "openai/gpt-4.1-mini")
        self.assertEqual(request["max_tokens"], 4000)
        prompt = request["messages"][0]["content"]
        self.assertEqual(prompt.count("- [News "), 30)
        self.assertEqual(result, "日本語")

    def test_fallback_keeps_the_20_most_recent_entries(self):
        entries = [
            {
                "title": f"News {index}",
                "link": f"https://example.test/{index}",
                "summary": "Summary",
                "published": (datetime.date(2026, 11, 1) + datetime.timedelta(days=index)).isoformat(),
            }
            for index in range(25)
        ]

        body = news.generate_simple(
            entries,
            datetime.date(2026, 11, 2),
            datetime.date(2026, 11, 8),
        )

        self.assertEqual(body.count("### ["), 20)
        self.assertIn("News 24", body)
        self.assertNotIn("News 4]", body)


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


if __name__ == "__main__":
    unittest.main()
