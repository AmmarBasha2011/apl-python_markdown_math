"""مولّد تلقائياً — مكتبة python_markdown_math لـ APL.

مكتبة mdx_math للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mdx_math، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_MARKDOWN_MATH_FUNCS = {
    "مدكس_ماث_جيت_لاب_بريبروسيسور": "mdx_math.GitLabPreprocessor",
    "مدكس_ماث_جيت_لاب_بريبروسيسور_شغّل": "mdx_math.GitLabPreprocessor.run",
    "مدكس_ماث_ديسبلي_ماث_باتيرن": "mdx_math.DisplayMathPattern",
    "مدكس_ماث_ديسبلي_ماث_باتيرن_هاندل_طابق": "mdx_math.DisplayMathPattern.handleMatch",
    "مدكس_ماث_ماث_يكستينسيون": "mdx_math.MathExtension",
    "مدكس_ماث_ماث_يكستينسيون_مدّد_ماركدون": "mdx_math.MathExtension.extendMarkdown",
    "مدكس_ماث_ماك_يكستينسيون": "mdx_math.makeExtension",
    "مدكس_ماث_ينلين_ماث_باتيرن": "mdx_math.InlineMathPattern",
    "مدكس_ماث_ينلين_ماث_باتيرن_هاندل_طابق": "mdx_math.InlineMathPattern.handleMatch",
}

PYTHON_MARKDOWN_MATH_CONSTS = {
}

IMPORT_MODULES = ['mdx_math']
IMPORT_CHECK = r"(?<![\w.])(?:mdx_math)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_MARKDOWN_MATH_HELP = [
    "# python_markdown_math - مكتبة mdx_math للغة APL",
]

_PYTHON_MARKDOWN_MATH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_markdown_math_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_MARKDOWN_MATH_CONSTS:
        return PYTHON_MARKDOWN_MATH_CONSTS[word]
    if word in PYTHON_MARKDOWN_MATH_FUNCS:
        return PYTHON_MARKDOWN_MATH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_MARKDOWN_MATH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_MARKDOWN_MATH_TOKEN.sub(_python_markdown_math_replace, text)
