Last updated: 2026-12-05

# مكتبة cli_helpers للغة APL

مكتبة cli_helpers للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cli_helpers`.

## التثبيت

```
عمار مكتبة تحميل cli_helpers
```

أو من داخل مشروعك:

```apl
استورد cli_helpers
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cli_helpers`، فلازم تكون متسطبة:

```
pip install cli_helpers
```

## الكلمات اللي بتضيفها

**69 عنصراً عربياً** (الدوال: 58، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كلي_هيلبيرس_إعداد_إعداد` | `cli_helpers.config.Config` | دالة |
| `كلي_هيلبيرس_إعداد_إعداد_اديتيونال_فيليس` | `cli_helpers.config.Config.additional_files` | دالة |
| `كلي_هيلبيرس_إعداد_إعداد_اقرأ` | `cli_helpers.config.Config.read` | دالة |
| `كلي_هيلبيرس_إعداد_إعداد_اقرأ_إعداد_فيليس` | `cli_helpers.config.Config.read_config_files` | دالة |
| `كلي_هيلبيرس_إعداد_إعداد_اقرأ_إعداد_ملف` | `cli_helpers.config.Config.read_config_file` | دالة |
| `كلي_هيلبيرس_إعداد_إعداد_اقرأ_افتراضي_إعداد` | `cli_helpers.config.Config.read_default_config` | دالة |
| `كلي_هيلبيرس_إعداد_إعداد_اكتب` | `cli_helpers.config.Config.write` | دالة |
| `كلي_هيلبيرس_إعداد_إعداد_اكتب_افتراضي_إعداد` | `cli_helpers.config.Config.write_default_config` | دالة |
| `كلي_هيلبيرس_إعداد_إعداد_خطأ` | `cli_helpers.config.ConfigError` | دالة |
| `كلي_هيلبيرس_إعداد_إعداد_سيستيم_إعداد_فيليس` | `cli_helpers.config.Config.system_config_files` | دالة |
| `كلي_هيلبيرس_إعداد_إعداد_كل_إعداد_فيليس` | `cli_helpers.config.Config.all_config_files` | دالة |
| `كلي_هيلبيرس_إعداد_إعداد_وسير_إعداد_ملف` | `cli_helpers.config.Config.user_config_file` | دالة |
| `كلي_هيلبيرس_إعداد_افتراضي_إعداد_فاليداتيون_خطأ` | `cli_helpers.config.DefaultConfigValidationError` | دالة |
| `كلي_هيلبيرس_إعداد_جلب_سيستيم_إعداد_ديرس` | `cli_helpers.config.get_system_config_dirs` | دالة |
| `كلي_هيلبيرس_إعداد_جلب_وسير_إعداد_دير` | `cli_helpers.config.get_user_config_dir` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_اوتبوت_فورماتير_اوتبوت_فورمات_هاندلير` | `cli_helpers.tabular_output.output_formatter.OutputFormatHandler` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_اوتبوت_فورماتير_تابولار_اوتبوت_فورماتير` | `cli_helpers.tabular_output.output_formatter.TabularOutputFormatter` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_اوتبوت_فورماتير_تابولار_اوتبوت_فورماتير_ريجيستير_جديد_فورماتير` | `cli_helpers.tabular_output.output_formatter.TabularOutputFormatter.register_new_formatter` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_اوتبوت_فورماتير_تابولار_اوتبوت_فورماتير_فورمات_اوتبوت` | `cli_helpers.tabular_output.output_formatter.TabularOutputFormatter.format_output` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_اوتبوت_فورماتير_فورمات_اوتبوت` | `cli_helpers.tabular_output.output_formatter.format_output` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_اليجن_ديسيمالس` | `cli_helpers.tabular_output.preprocessors.align_decimals` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_بايتات_إلى_نص` | `cli_helpers.tabular_output.preprocessors.bytes_to_string` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_ترونكات_نص` | `cli_helpers.tabular_output.preprocessors.truncate_string` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_ستيل_اوتبوت` | `cli_helpers.tabular_output.preprocessors.style_output` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_فورمات_أرقام` | `cli_helpers.tabular_output.preprocessors.format_numbers` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_فورمات_تيميستامبس` | `cli_helpers.tabular_output.preprocessors.format_timestamps` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_كوت_وهيتيسباسيس` | `cli_helpers.tabular_output.preprocessors.quote_whitespaces` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_كونفيرت_إلى_نص` | `cli_helpers.tabular_output.preprocessors.convert_to_string` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_كونفيرت_إلى_ونديكوديد_نص` | `cli_helpers.tabular_output.preprocessors.convert_to_undecoded_string` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_وفيريد_تاب_قيمة` | `cli_helpers.tabular_output.preprocessors.override_tab_value` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_وفيريد_ميسينج_قيمة` | `cli_helpers.tabular_output.preprocessors.override_missing_value` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_يسكاب_نيولينيس` | `cli_helpers.tabular_output.preprocessors.escape_newlines` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_تسف_اوتبوت_ادابتير_ادابتير` | `cli_helpers.tabular_output.tsv_output_adapter.adapter` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_جدولة_ادابتير_ادابتير` | `cli_helpers.tabular_output.tabulate_adapter.adapter` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_جدولة_ادابتير_جلب_بريبروسيسورس` | `cli_helpers.tabular_output.tabulate_adapter.get_preprocessors` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_جدولة_ادابتير_ستيل_اوتبوت_تابل` | `cli_helpers.tabular_output.tabulate_adapter.style_output_table` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_جدولة_ادابتير_يملك_جديد_بريسيرف_وهيتيسباك_ارج` | `cli_helpers.tabular_output.tabulate_adapter.has_new_preserve_whitespace_arg` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_جسون_اوتبوت_ادابتير_ادابتير` | `cli_helpers.tabular_output.json_output_adapter.adapter` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_جسون_اوتبوت_ادابتير_كوستوم_ينكودير` | `cli_helpers.tabular_output.json_output_adapter.CustomEncoder` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_جسون_اوتبوت_ادابتير_كوستوم_ينكودير_افتراضي` | `cli_helpers.tabular_output.json_output_adapter.CustomEncoder.default` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_ديليميتيد_اوتبوت_ادابتير_ادابتير` | `cli_helpers.tabular_output.delimited_output_adapter.adapter` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_ديليميتيد_اوتبوت_ادابتير_لينيوريتير` | `cli_helpers.tabular_output.delimited_output_adapter.linewriter` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_ديليميتيد_اوتبوت_ادابتير_لينيوريتير_اكتب` | `cli_helpers.tabular_output.delimited_output_adapter.linewriter.write` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_ديليميتيد_اوتبوت_ادابتير_لينيوريتير_ريسيت` | `cli_helpers.tabular_output.delimited_output_adapter.linewriter.reset` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_فيرتيكال_تابل_ادابتير_ادابتير` | `cli_helpers.tabular_output.vertical_table_adapter.adapter` | دالة |
| `كلي_هيلبيرس_تابولار_اوتبوت_فيرتيكال_تابل_ادابتير_فيرتيكال_تابل` | `cli_helpers.tabular_output.vertical_table_adapter.vertical_table` | دالة |
| `كلي_هيلبيرس_وتيلس_إلى_نص` | `cli_helpers.utils.to_string` | دالة |
| `كلي_هيلبيرس_وتيلس_إلى_هيكس_يف_بين` | `cli_helpers.utils.to_hex_if_bin` | دالة |
| `كلي_هيلبيرس_وتيلس_إلى_ونديكوديد_نص` | `cli_helpers.utils.to_undecoded_string` | دالة |
| `كلي_هيلبيرس_وتيلس_بايتات_إلى_نص` | `cli_helpers.utils.bytes_to_string` | دالة |
| `كلي_هيلبيرس_وتيلس_ترونكات_نص` | `cli_helpers.utils.truncate_string` | دالة |
| `كلي_هيلبيرس_وتيلس_ريبلاك` | `cli_helpers.utils.replace` | دالة |
| `كلي_هيلبيرس_وتيلس_ستريب_انسي` | `cli_helpers.utils.strip_ansi` | دالة |
| `كلي_هيلبيرس_وتيلس_ستيل_فيلد` | `cli_helpers.utils.style_field` | دالة |
| `كلي_هيلبيرس_وتيلس_صفّي_ستيل_تابل` | `cli_helpers.utils.filter_style_table` | دالة |
| `كلي_هيلبيرس_وتيلس_صفّي_قاموس_حسب_مفتاح` | `cli_helpers.utils.filter_dict_by_key` | دالة |
| `كلي_هيلبيرس_وتيلس_فريد_عناصر` | `cli_helpers.utils.unique_items` | دالة |
| `كلي_هيلبيرس_وتيلس_ينتلين` | `cli_helpers.utils.intlen` | دالة |
| `كلي_هيلبيرس_إعداد_MAC` | `cli_helpers.config.MAC` | ثابت |
| `كلي_هيلبيرس_إعداد_WIN` | `cli_helpers.config.WIN` | ثابت |
| `كلي_هيلبيرس_تابولار_اوتبوت_اوتبوت_فورماتير_MAX_FIELD_WIDTH` | `cli_helpers.tabular_output.output_formatter.MAX_FIELD_WIDTH` | ثابت |
| `كلي_هيلبيرس_تابولار_اوتبوت_اوتبوت_فورماتير_ميسينج_VALUE` | `cli_helpers.tabular_output.output_formatter.MISSING_VALUE` | ثابت |
| `كلي_هيلبيرس_تابولار_اوتبوت_بريبروسيسورس_HAS_بيجمينتس` | `cli_helpers.tabular_output.preprocessors.HAS_PYGMENTS` | ثابت |
| `كلي_هيلبيرس_تابولار_اوتبوت_جدولة_ادابتير_HAS_بيجمينتس` | `cli_helpers.tabular_output.tabulate_adapter.HAS_PYGMENTS` | ثابت |
| `كلي_هيلبيرس_كومبات_HAS_بيجمينتس` | `cli_helpers.compat.HAS_PYGMENTS` | ثابت |
| `كلي_هيلبيرس_كومبات_MAC` | `cli_helpers.compat.MAC` | ثابت |
| `كلي_هيلبيرس_كومبات_PY2` | `cli_helpers.compat.PY2` | ثابت |
| `كلي_هيلبيرس_كومبات_WIN` | `cli_helpers.compat.WIN` | ثابت |
| `كلي_هيلبيرس_وتيلس_TYPE_تشيكينج` | `cli_helpers.utils.TYPE_CHECKING` | ثابت |
