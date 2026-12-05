"""مولّد تلقائياً — مكتبة cli_helpers لـ APL.

مكتبة cli_helpers للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cli_helpers، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLI_HELPERS_FUNCS = {
    "كلي_هيلبيرس_إعداد_إعداد": "cli_helpers.config.Config",
    "كلي_هيلبيرس_إعداد_إعداد_اديتيونال_فيليس": "cli_helpers.config.Config.additional_files",
    "كلي_هيلبيرس_إعداد_إعداد_اقرأ": "cli_helpers.config.Config.read",
    "كلي_هيلبيرس_إعداد_إعداد_اقرأ_إعداد_فيليس": "cli_helpers.config.Config.read_config_files",
    "كلي_هيلبيرس_إعداد_إعداد_اقرأ_إعداد_ملف": "cli_helpers.config.Config.read_config_file",
    "كلي_هيلبيرس_إعداد_إعداد_اقرأ_افتراضي_إعداد": "cli_helpers.config.Config.read_default_config",
    "كلي_هيلبيرس_إعداد_إعداد_اكتب": "cli_helpers.config.Config.write",
    "كلي_هيلبيرس_إعداد_إعداد_اكتب_افتراضي_إعداد": "cli_helpers.config.Config.write_default_config",
    "كلي_هيلبيرس_إعداد_إعداد_خطأ": "cli_helpers.config.ConfigError",
    "كلي_هيلبيرس_إعداد_إعداد_سيستيم_إعداد_فيليس": "cli_helpers.config.Config.system_config_files",
    "كلي_هيلبيرس_إعداد_إعداد_كل_إعداد_فيليس": "cli_helpers.config.Config.all_config_files",
    "كلي_هيلبيرس_إعداد_إعداد_وسير_إعداد_ملف": "cli_helpers.config.Config.user_config_file",
    "كلي_هيلبيرس_إعداد_افتراضي_إعداد_فاليداتيون_خطأ": "cli_helpers.config.DefaultConfigValidationError",
    "كلي_هيلبيرس_إعداد_جلب_سيستيم_إعداد_ديرس": "cli_helpers.config.get_system_config_dirs",
    "كلي_هيلبيرس_إعداد_جلب_وسير_إعداد_دير": "cli_helpers.config.get_user_config_dir",
    "كلي_هيلبيرس_تابولار_اوتبوت_اوتبوت_فورماتير_اوتبوت_فورمات_هاندلير": "cli_helpers.tabular_output.output_formatter.OutputFormatHandler",
    "كلي_هيلبيرس_تابولار_اوتبوت_اوتبوت_فورماتير_تابولار_اوتبوت_فورماتير": "cli_helpers.tabular_output.output_formatter.TabularOutputFormatter",
    "كلي_هيلبيرس_تابولار_اوتبوت_اوتبوت_فورماتير_تابولار_اوتبوت_فورماتير_ريجيستير_جديد_فورماتير": "cli_helpers.tabular_output.output_formatter.TabularOutputFormatter.register_new_formatter",
    "كلي_هيلبيرس_تابولار_اوتبوت_اوتبوت_فورماتير_تابولار_اوتبوت_فورماتير_فورمات_اوتبوت": "cli_helpers.tabular_output.output_formatter.TabularOutputFormatter.format_output",
    "كلي_هيلبيرس_تابولار_اوتبوت_اوتبوت_فورماتير_فورمات_اوتبوت": "cli_helpers.tabular_output.output_formatter.format_output",
    "كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_اليجن_ديسيمالس": "cli_helpers.tabular_output.preprocessors.align_decimals",
    "كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_بايتات_إلى_نص": "cli_helpers.tabular_output.preprocessors.bytes_to_string",
    "كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_ترونكات_نص": "cli_helpers.tabular_output.preprocessors.truncate_string",
    "كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_ستيل_اوتبوت": "cli_helpers.tabular_output.preprocessors.style_output",
    "كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_فورمات_أرقام": "cli_helpers.tabular_output.preprocessors.format_numbers",
    "كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_فورمات_تيميستامبس": "cli_helpers.tabular_output.preprocessors.format_timestamps",
    "كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_كوت_وهيتيسباسيس": "cli_helpers.tabular_output.preprocessors.quote_whitespaces",
    "كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_كونفيرت_إلى_نص": "cli_helpers.tabular_output.preprocessors.convert_to_string",
    "كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_كونفيرت_إلى_ونديكوديد_نص": "cli_helpers.tabular_output.preprocessors.convert_to_undecoded_string",
    "كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_وفيريد_تاب_قيمة": "cli_helpers.tabular_output.preprocessors.override_tab_value",
    "كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_وفيريد_ميسينج_قيمة": "cli_helpers.tabular_output.preprocessors.override_missing_value",
    "كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_يسكاب_نيولينيس": "cli_helpers.tabular_output.preprocessors.escape_newlines",
    "كلي_هيلبيرس_تابولار_اوتبوت_تسف_اوتبوت_ادابتير_ادابتير": "cli_helpers.tabular_output.tsv_output_adapter.adapter",
    "كلي_هيلبيرس_تابولار_اوتبوت_جدولة_ادابتير_ادابتير": "cli_helpers.tabular_output.tabulate_adapter.adapter",
    "كلي_هيلبيرس_تابولار_اوتبوت_جدولة_ادابتير_جلب_بريبروسيسورس": "cli_helpers.tabular_output.tabulate_adapter.get_preprocessors",
    "كلي_هيلبيرس_تابولار_اوتبوت_جدولة_ادابتير_ستيل_اوتبوت_تابل": "cli_helpers.tabular_output.tabulate_adapter.style_output_table",
    "كلي_هيلبيرس_تابولار_اوتبوت_جدولة_ادابتير_يملك_جديد_بريسيرف_وهيتيسباك_ارج": "cli_helpers.tabular_output.tabulate_adapter.has_new_preserve_whitespace_arg",
    "كلي_هيلبيرس_تابولار_اوتبوت_جسون_اوتبوت_ادابتير_ادابتير": "cli_helpers.tabular_output.json_output_adapter.adapter",
    "كلي_هيلبيرس_تابولار_اوتبوت_جسون_اوتبوت_ادابتير_كوستوم_ينكودير": "cli_helpers.tabular_output.json_output_adapter.CustomEncoder",
    "كلي_هيلبيرس_تابولار_اوتبوت_جسون_اوتبوت_ادابتير_كوستوم_ينكودير_افتراضي": "cli_helpers.tabular_output.json_output_adapter.CustomEncoder.default",
    "كلي_هيلبيرس_تابولار_اوتبوت_ديليميتيد_اوتبوت_ادابتير_ادابتير": "cli_helpers.tabular_output.delimited_output_adapter.adapter",
    "كلي_هيلبيرس_تابولار_اوتبوت_ديليميتيد_اوتبوت_ادابتير_لينيوريتير": "cli_helpers.tabular_output.delimited_output_adapter.linewriter",
    "كلي_هيلبيرس_تابولار_اوتبوت_ديليميتيد_اوتبوت_ادابتير_لينيوريتير_اكتب": "cli_helpers.tabular_output.delimited_output_adapter.linewriter.write",
    "كلي_هيلبيرس_تابولار_اوتبوت_ديليميتيد_اوتبوت_ادابتير_لينيوريتير_ريسيت": "cli_helpers.tabular_output.delimited_output_adapter.linewriter.reset",
    "كلي_هيلبيرس_تابولار_اوتبوت_فيرتيكال_تابل_ادابتير_ادابتير": "cli_helpers.tabular_output.vertical_table_adapter.adapter",
    "كلي_هيلبيرس_تابولار_اوتبوت_فيرتيكال_تابل_ادابتير_فيرتيكال_تابل": "cli_helpers.tabular_output.vertical_table_adapter.vertical_table",
    "كلي_هيلبيرس_وتيلس_إلى_نص": "cli_helpers.utils.to_string",
    "كلي_هيلبيرس_وتيلس_إلى_هيكس_يف_بين": "cli_helpers.utils.to_hex_if_bin",
    "كلي_هيلبيرس_وتيلس_إلى_ونديكوديد_نص": "cli_helpers.utils.to_undecoded_string",
    "كلي_هيلبيرس_وتيلس_بايتات_إلى_نص": "cli_helpers.utils.bytes_to_string",
    "كلي_هيلبيرس_وتيلس_ترونكات_نص": "cli_helpers.utils.truncate_string",
    "كلي_هيلبيرس_وتيلس_ريبلاك": "cli_helpers.utils.replace",
    "كلي_هيلبيرس_وتيلس_ستريب_انسي": "cli_helpers.utils.strip_ansi",
    "كلي_هيلبيرس_وتيلس_ستيل_فيلد": "cli_helpers.utils.style_field",
    "كلي_هيلبيرس_وتيلس_صفّي_ستيل_تابل": "cli_helpers.utils.filter_style_table",
    "كلي_هيلبيرس_وتيلس_صفّي_قاموس_حسب_مفتاح": "cli_helpers.utils.filter_dict_by_key",
    "كلي_هيلبيرس_وتيلس_فريد_عناصر": "cli_helpers.utils.unique_items",
    "كلي_هيلبيرس_وتيلس_ينتلين": "cli_helpers.utils.intlen",
}

CLI_HELPERS_CONSTS = {
    "كلي_هيلبيرس_إعداد_MAC": "cli_helpers.config.MAC",
    "كلي_هيلبيرس_إعداد_WIN": "cli_helpers.config.WIN",
    "كلي_هيلبيرس_تابولار_اوتبوت_اوتبوت_فورماتير_MAX_FIELD_WIDTH": "cli_helpers.tabular_output.output_formatter.MAX_FIELD_WIDTH",
    "كلي_هيلبيرس_تابولار_اوتبوت_اوتبوت_فورماتير_ميسينج_VALUE": "cli_helpers.tabular_output.output_formatter.MISSING_VALUE",
    "كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_HAS_بيجمينتس": "cli_helpers.tabular_output.preprocessors.HAS_PYGMENTS",
    "كلي_هيلبيرس_تابولار_اوتبوت_جدولة_ادابتير_HAS_بيجمينتس": "cli_helpers.tabular_output.tabulate_adapter.HAS_PYGMENTS",
    "كلي_هيلبيرس_كومبات_HAS_بيجمينتس": "cli_helpers.compat.HAS_PYGMENTS",
    "كلي_هيلبيرس_كومبات_MAC": "cli_helpers.compat.MAC",
    "كلي_هيلبيرس_كومبات_PY2": "cli_helpers.compat.PY2",
    "كلي_هيلبيرس_كومبات_WIN": "cli_helpers.compat.WIN",
    "كلي_هيلبيرس_وتيلس_TYPE_تشيكينج": "cli_helpers.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['cli_helpers', 'cli_helpers.compat', 'cli_helpers.config', 'cli_helpers.tabular_output.delimited_output_adapter', 'cli_helpers.tabular_output.json_output_adapter', 'cli_helpers.tabular_output.output_formatter', 'cli_helpers.tabular_output.preprocessors', 'cli_helpers.tabular_output.tabulate_adapter', 'cli_helpers.tabular_output.tsv_output_adapter', 'cli_helpers.tabular_output.vertical_table_adapter', 'cli_helpers.utils']
IMPORT_CHECK = r"(?<![\w.])(?:cli_helpers)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLI_HELPERS_HELP = [
    "# cli_helpers - مكتبة cli_helpers للغة APL",
]

_CLI_HELPERS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cli_helpers_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLI_HELPERS_CONSTS:
        return CLI_HELPERS_CONSTS[word]
    if word in CLI_HELPERS_FUNCS:
        return CLI_HELPERS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLI_HELPERS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLI_HELPERS_TOKEN.sub(_cli_helpers_replace, text)
