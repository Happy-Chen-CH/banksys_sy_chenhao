"""应用入口与可导入性测试."""


class TestAppImports:
    """验证核心模块可被正确导入。"""

    def test_import_src(self):
        """src 包可导入。"""
        import src

        assert src is not None

    def test_import_ui_analysis(self):
        """ui_analysis 模块可导入。"""
        from src import ui_analysis

        assert ui_analysis is not None

    def test_import_ui_prediction(self):
        """ui_prediction 模块可导入。"""
        from src import ui_prediction

        assert ui_prediction is not None
