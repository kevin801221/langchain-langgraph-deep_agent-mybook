"""離線驗收，使用真實書稿及可控的選段器。"""
import unittest

from langchain_core.runnables import RunnableLambda

from ask import BOOK, Index, Selection, make_graph, passages


class BookSearchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = Index(passages(BOOK))

    def test_chapter_and_exact_source(self):
        app = make_graph(self.index)
        for query, chapter in [
            ("resume 重跑整個節點", "Ch11"),
            ("thread_id checkpointer", "Ch08"),
            ("reducer 平行衝突", "Ch06"),
            ("Pregel super-step", "Ch07"),
            ("store 長期記憶", "Ch14"),
        ]:
            with self.subTest(query=query):
                hits = app.invoke({"question": query})["selected"]
                self.assertIn(chapter, [d.metadata["file"][:4] for d in hits])
                for doc in hits:
                    lines = (BOOK / doc.metadata["file"]).read_text(encoding="utf-8").splitlines()
                    self.assertEqual(doc.page_content, lines[doc.metadata["line"] - 1])

    def test_no_evidence_skips_selector(self):
        selector = RunnableLambda(lambda _: self.fail("沒有候選時不應呼叫選段器"))
        app = make_graph(self.index, selector)
        for query in ("太陽系行星公轉時間", "  ", "什麼"):
            self.assertEqual(app.invoke({"question": query})["selected"], [])

    def test_selection_is_bounded(self):
        for number in (0, -1, 2, 99):
            with self.subTest(number=number):
                selector = RunnableLambda(lambda _, n=number: Selection(number=n))
                state = make_graph(self.index, selector).invoke({"question": "thread_id checkpointer"})
                expected = [state["candidates"][1]] if number == 2 else []
                self.assertEqual(state["selected"], expected)


if __name__ == "__main__":
    unittest.main()
