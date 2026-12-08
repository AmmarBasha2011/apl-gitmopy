"""مولّد تلقائياً — مكتبة gitmopy لـ APL.

مكتبة gitmopy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gitmopy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GITMOPY_FUNCS = {
    "جيتموبي_برومبت_GMP_كومبليتير": "gitmopy.prompt.GMPCompleter",
    "جيتموبي_برومبت_GMP_كومبليتير_جلب_كومبليتيونس": "gitmopy.prompt.GMPCompleter.get_completions",
    "جيتموبي_برومبت_إعداد_برومبت": "gitmopy.prompt.config_prompt",
    "جيتموبي_برومبت_تري_فونك_ويث_كيبورد_ينتيروبت": "gitmopy.prompt.try_func_with_keyboard_interrupt",
    "جيتموبي_برومبت_تشوس_ريموت_برومبت": "gitmopy.prompt.choose_remote_prompt",
    "جيتموبي_برومبت_جيت_أضف_برومبت": "gitmopy.prompt.git_add_prompt",
    "جيتموبي_برومبت_ضبط_وبستريم_برومبت": "gitmopy.prompt.set_upstream_prompt",
    "جيتموبي_برومبت_كوميت_برومبت": "gitmopy.prompt.commit_prompt",
    "جيتموبي_برومبت_وهات_نو_برومبت": "gitmopy.prompt.what_now_prompt",
    "جيتموبي_جيت_جلب_ستاجيد": "gitmopy.git.get_staged",
    "جيتموبي_جيت_جلب_فيليس_ستاتوس": "gitmopy.git.get_files_status",
    "جيتموبي_جيت_جلب_ونتراكيد": "gitmopy.git.get_untracked",
    "جيتموبي_جيت_جلب_ونستاجيد": "gitmopy.git.get_unstaged",
    "جيتموبي_جيت_فورمات_ريموتيس_ديف": "gitmopy.git.format_remotes_diff",
    "جيتموبي_جيت_فيتش_كل": "gitmopy.git.fetch_all",
    "جيتموبي_جيت_كاتش_ريموت_استثناء": "gitmopy.git.CatchRemoteException",
    "جيتموبي_جيت_كوميتس_اهيد": "gitmopy.git.commits_ahead",
    "جيتموبي_جيت_كوميتس_بيهيند": "gitmopy.git.commits_behind",
    "جيتموبي_جيت_ونستاج": "gitmopy.git.unstage",
    "جيتموبي_جيت_يملك_وبستريمس": "gitmopy.git.has_upstreams",
    "جيتموبي_كلي_إعداد": "gitmopy.cli.config",
    "جيتموبي_كلي_بدء": "gitmopy.cli.start",
    "جيتموبي_كلي_بوش_كلي": "gitmopy.cli.push_cli",
    "جيتموبي_كلي_بول_كلي": "gitmopy.cli.pull_cli",
    "جيتموبي_كلي_شاولد_كوميت_اجين": "gitmopy.cli.should_commit_again",
    "جيتموبي_كلي_كاتش_كيبورد_ينتيروبت": "gitmopy.cli.catch_keyboard_interrupt",
    "جيتموبي_كلي_كوميت": "gitmopy.cli.commit",
    "جيتموبي_كلي_معلومات": "gitmopy.cli.info",
    "جيتموبي_هيستوري_تيميستامب": "gitmopy.history.timestamp",
    "جيتموبي_هيستوري_جيتموجيس_سيتوب": "gitmopy.history.gitmojis_setup",
    "جيتموبي_هيستوري_حمّل_هيستوري": "gitmopy.history.load_history",
    "جيتموبي_هيستوري_رتّب_يموجيس_حسب_تيميستامب": "gitmopy.history.sort_emojis_by_timestamp",
    "جيتموبي_هيستوري_ساف_إلى_هيستوري": "gitmopy.history.save_to_history",
    "جيتموبي_وتيلس_امسح_سطر_اند_موف_وب": "gitmopy.utils.clear_line_and_move_up",
    "جيتموبي_وتيلس_برينت_ستاجيد_فيليس": "gitmopy.utils.print_staged_files",
    "جيتموبي_وتيلس_تشويك_سيباراتور": "gitmopy.utils.choice_separator",
    "جيتموبي_وتيلس_تشيك_إعداد": "gitmopy.utils.check_config",
    "جيتموبي_وتيلس_تيرمينال_سيباراتور": "gitmopy.utils.terminal_separator",
    "جيتموبي_وتيلس_حمّل_إعداد": "gitmopy.utils.load_config",
    "جيتموبي_وتيلس_حمّل_وسير_جيتموجيس": "gitmopy.utils.load_user_gitmojis",
    "جيتموبي_وتيلس_ريسولف_مسار": "gitmopy.utils.resolve_path",
    "جيتموبي_وتيلس_ساف_إعداد": "gitmopy.utils.save_config",
    "جيتموبي_وتيلس_ساف_كابيتاليز": "gitmopy.utils.safe_capitalize",
    "جيتموبي_وتيلس_ستاندارد_ويدث_يموجي": "gitmopy.utils.standard_width_emoji",
    "جيتموبي_وتيلس_ضبط_بدء_خيارات": "gitmopy.utils.set_start_options",
    "جيتموبي_وتيلس_فاليدات_وسير_يموجيس": "gitmopy.utils.validate_user_emojis",
    "جيتموبي_وتيلس_كول": "gitmopy.utils.col",
    "جيتموبي_وتيلس_ميساج_فروم_كوميت_قاموس": "gitmopy.utils.message_from_commit_dict",
}

GITMOPY_CONSTS = {
}

IMPORT_MODULES = ['gitmopy', 'gitmopy.cli', 'gitmopy.git', 'gitmopy.history', 'gitmopy.prompt', 'gitmopy.utils']
IMPORT_CHECK = r"(?<![\w.])(?:gitmopy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GITMOPY_HELP = [
    "# gitmopy - مكتبة gitmopy للغة APL",
]

_GITMOPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gitmopy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GITMOPY_CONSTS:
        return GITMOPY_CONSTS[word]
    if word in GITMOPY_FUNCS:
        return GITMOPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GITMOPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GITMOPY_TOKEN.sub(_gitmopy_replace, text)
