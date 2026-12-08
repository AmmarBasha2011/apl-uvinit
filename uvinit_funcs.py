"""مولّد تلقائياً — مكتبة uvinit لـ APL.

مكتبة uvinit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية uvinit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UVINIT_FUNCS = {
    "وفينيت_جيثوب_سيتينجس_جلب_جيت_إعداد_قيمة": "uvinit.github_settings.get_git_config_value",
    "وفينيت_جيثوب_سيتينجس_جيت_هوب_ديفاولتس": "uvinit.github_settings.GitHubDefaults",
    "وفينيت_جيثوب_وركفلو_إنشاء_ور_كونفيرم_جيثوب_ريبو": "uvinit.github_workflow.create_or_confirm_github_repo",
    "وفينيت_جيثوب_وركفلو_برينت_جيت_سيتوب_هيلب": "uvinit.github_workflow.print_git_setup_help",
    "وفينيت_جيثوب_وركفلو_برينت_ينكومبليت_جيت_سيتوب": "uvinit.github_workflow.print_incomplete_git_setup",
    "وفينيت_جيثوب_وركفلو_جيثوب_ريبو_ورل": "uvinit.github_workflow.github_repo_url",
    "وفينيت_جيثوب_وركفلو_غ_اوثينتيكات": "uvinit.github_workflow.gh_authenticate",
    "وفينيت_جيثوب_وركفلو_ينيت_جيت_ريبو": "uvinit.github_workflow.init_git_repo",
    "وفينيت_شيل_وتيلس_برينت_خطأ": "uvinit.shell_utils.print_error",
    "وفينيت_شيل_وتيلس_برينت_ستاتوس": "uvinit.shell_utils.print_status",
    "وفينيت_شيل_وتيلس_برينت_سوبتل": "uvinit.shell_utils.print_subtle",
    "وفينيت_شيل_وتيلس_برينت_سوكسيس": "uvinit.shell_utils.print_success",
    "وفينيت_شيل_وتيلس_برينت_فيليد": "uvinit.shell_utils.print_failed",
    "وفينيت_شيل_وتيلس_برينت_كانسيليد": "uvinit.shell_utils.print_cancelled",
    "وفينيت_شيل_وتيلس_برينت_وارنينج": "uvinit.shell_utils.print_warning",
    "وفينيت_شيل_وتيلس_ربرينت": "uvinit.shell_utils.rprint",
    "وفينيت_شيل_وتيلس_شغّل_كوماند_ويث_كونفيرماتيون": "uvinit.shell_utils.run_command_with_confirmation",
    "وفينيت_شيل_وتيلس_شغّل_كوماندس_تسلسل": "uvinit.shell_utils.run_commands_sequence",
    "وفينيت_شيل_وتيلس_فيليد": "uvinit.shell_utils.Failed",
    "وفينيت_شيل_وتيلس_كانسيليد": "uvinit.shell_utils.Cancelled",
    "وفينيت_كوبير_وركفلو_اقرأ_كوبير_انسويرس": "uvinit.copier_workflow.read_copier_answers",
    "وفينيت_كوبير_وركفلو_انسخ_تيمبلات": "uvinit.copier_workflow.copy_template",
    "وفينيت_وفينيت_بويلد_بارسير": "uvinit.uvinit.build_parser",
    "وفينيت_وفينيت_جلب_اب_فيرسيون": "uvinit.uvinit.get_app_version",
    "وفينيت_وفينيت_مين": "uvinit.uvinit.main",
}

UVINIT_CONSTS = {
    "وفينيت_APP_NAME": "uvinit.APP_NAME",
    "وفينيت_افتراضي_تيمبلات": "uvinit.DEFAULT_TEMPLATE",
    "وفينيت_ديسكريبتيون": "uvinit.DESCRIPTION",
    "وفينيت_كوبير_وركفلو_افتراضي_تيمبلات": "uvinit.copier_workflow.DEFAULT_TEMPLATE",
    "وفينيت_وفينيت_APP_NAME": "uvinit.uvinit.APP_NAME",
    "وفينيت_وفينيت_افتراضي_تيمبلات": "uvinit.uvinit.DEFAULT_TEMPLATE",
    "وفينيت_وفينيت_ديسكريبتيون": "uvinit.uvinit.DESCRIPTION",
}

IMPORT_MODULES = ['uvinit', 'uvinit.copier_workflow', 'uvinit.github_settings', 'uvinit.github_workflow', 'uvinit.main_workflow', 'uvinit.shell_utils', 'uvinit.uvinit']
IMPORT_CHECK = r"(?<![\w.])(?:uvinit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UVINIT_HELP = [
    "# uvinit - مكتبة uvinit للغة APL",
]

_UVINIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _uvinit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UVINIT_CONSTS:
        return UVINIT_CONSTS[word]
    if word in UVINIT_FUNCS:
        return UVINIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UVINIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UVINIT_TOKEN.sub(_uvinit_replace, text)
