import contextlib
import datetime
import importlib
import io
import os
import sys
import tempfile
import types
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
            mock.patch.object(news, "AZURE_FEEDS", ["feed"]),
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
            mock.patch.object(news, "AZURE_FEEDS", ["feed"]),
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
            mock.patch.object(news, "AZURE_FEEDS", ["feed"]),
            mock.patch.object(news, "fetch_entries") as fetch_entries,
        ):
            news.generate_post(self.start, self.end, "token")

        fetch_entries.assert_not_called()
        with open(self.filepath, encoding="utf-8") as post:
            self.assertEqual(post.read(), "既存の記事")

    def test_successful_regeneration_preserves_existing_publish_date(self):
        self.create_existing_post("---\ndate: 2026-11-09\ndraft: false\n---\n古い本文")
        entry = {
            "title": "Azure update",
            "link": "https://example.test/update",
            "summary": "Summary",
            "published": "2026-11-03",
        }
        with (
            mock.patch.object(news, "AZURE_FEEDS", ["feed"]),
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
        self.assertIn("News 29", prompt)
        self.assertNotIn("News 30", prompt)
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


if __name__ == "__main__":
    unittest.main()
