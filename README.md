Last updated: 2026-12-08

# مكتبة gitmopy للغة APL

مكتبة gitmopy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gitmopy`.

## التثبيت

```
عمار مكتبة تحميل gitmopy
```

أو من داخل مشروعك:

```apl
استورد gitmopy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gitmopy`، فلازم تكون متسطبة:

```
pip install gitmopy
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 48، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيتموبي_برومبت_GMP_كومبليتير` | `gitmopy.prompt.GMPCompleter` | دالة |
| `جيتموبي_برومبت_GMP_كومبليتير_جلب_كومبليتيونس` | `gitmopy.prompt.GMPCompleter.get_completions` | دالة |
| `جيتموبي_برومبت_إعداد_برومبت` | `gitmopy.prompt.config_prompt` | دالة |
| `جيتموبي_برومبت_تري_فونك_ويث_كيبورد_ينتيروبت` | `gitmopy.prompt.try_func_with_keyboard_interrupt` | دالة |
| `جيتموبي_برومبت_تشوس_ريموت_برومبت` | `gitmopy.prompt.choose_remote_prompt` | دالة |
| `جيتموبي_برومبت_جيت_أضف_برومبت` | `gitmopy.prompt.git_add_prompt` | دالة |
| `جيتموبي_برومبت_ضبط_وبستريم_برومبت` | `gitmopy.prompt.set_upstream_prompt` | دالة |
| `جيتموبي_برومبت_كوميت_برومبت` | `gitmopy.prompt.commit_prompt` | دالة |
| `جيتموبي_برومبت_وهات_نو_برومبت` | `gitmopy.prompt.what_now_prompt` | دالة |
| `جيتموبي_جيت_جلب_ستاجيد` | `gitmopy.git.get_staged` | دالة |
| `جيتموبي_جيت_جلب_فيليس_ستاتوس` | `gitmopy.git.get_files_status` | دالة |
| `جيتموبي_جيت_جلب_ونتراكيد` | `gitmopy.git.get_untracked` | دالة |
| `جيتموبي_جيت_جلب_ونستاجيد` | `gitmopy.git.get_unstaged` | دالة |
| `جيتموبي_جيت_فورمات_ريموتيس_ديف` | `gitmopy.git.format_remotes_diff` | دالة |
| `جيتموبي_جيت_فيتش_كل` | `gitmopy.git.fetch_all` | دالة |
| `جيتموبي_جيت_كاتش_ريموت_استثناء` | `gitmopy.git.CatchRemoteException` | دالة |
| `جيتموبي_جيت_كوميتس_اهيد` | `gitmopy.git.commits_ahead` | دالة |
| `جيتموبي_جيت_كوميتس_بيهيند` | `gitmopy.git.commits_behind` | دالة |
| `جيتموبي_جيت_ونستاج` | `gitmopy.git.unstage` | دالة |
| `جيتموبي_جيت_يملك_وبستريمس` | `gitmopy.git.has_upstreams` | دالة |
| `جيتموبي_كلي_إعداد` | `gitmopy.cli.config` | دالة |
| `جيتموبي_كلي_بدء` | `gitmopy.cli.start` | دالة |
| `جيتموبي_كلي_بوش_كلي` | `gitmopy.cli.push_cli` | دالة |
| `جيتموبي_كلي_بول_كلي` | `gitmopy.cli.pull_cli` | دالة |
| `جيتموبي_كلي_شاولد_كوميت_اجين` | `gitmopy.cli.should_commit_again` | دالة |
| `جيتموبي_كلي_كاتش_كيبورد_ينتيروبت` | `gitmopy.cli.catch_keyboard_interrupt` | دالة |
| `جيتموبي_كلي_كوميت` | `gitmopy.cli.commit` | دالة |
| `جيتموبي_كلي_معلومات` | `gitmopy.cli.info` | دالة |
| `جيتموبي_هيستوري_تيميستامب` | `gitmopy.history.timestamp` | دالة |
| `جيتموبي_هيستوري_جيتموجيس_سيتوب` | `gitmopy.history.gitmojis_setup` | دالة |
| `جيتموبي_هيستوري_حمّل_هيستوري` | `gitmopy.history.load_history` | دالة |
| `جيتموبي_هيستوري_رتّب_يموجيس_حسب_تيميستامب` | `gitmopy.history.sort_emojis_by_timestamp` | دالة |
| `جيتموبي_هيستوري_ساف_إلى_هيستوري` | `gitmopy.history.save_to_history` | دالة |
| `جيتموبي_وتيلس_امسح_سطر_اند_موف_وب` | `gitmopy.utils.clear_line_and_move_up` | دالة |
| `جيتموبي_وتيلس_برينت_ستاجيد_فيليس` | `gitmopy.utils.print_staged_files` | دالة |
| `جيتموبي_وتيلس_تشويك_سيباراتور` | `gitmopy.utils.choice_separator` | دالة |
| `جيتموبي_وتيلس_تشيك_إعداد` | `gitmopy.utils.check_config` | دالة |
| `جيتموبي_وتيلس_تيرمينال_سيباراتور` | `gitmopy.utils.terminal_separator` | دالة |
| `جيتموبي_وتيلس_حمّل_إعداد` | `gitmopy.utils.load_config` | دالة |
| `جيتموبي_وتيلس_حمّل_وسير_جيتموجيس` | `gitmopy.utils.load_user_gitmojis` | دالة |
| `جيتموبي_وتيلس_ريسولف_مسار` | `gitmopy.utils.resolve_path` | دالة |
| `جيتموبي_وتيلس_ساف_إعداد` | `gitmopy.utils.save_config` | دالة |
| `جيتموبي_وتيلس_ساف_كابيتاليز` | `gitmopy.utils.safe_capitalize` | دالة |
| `جيتموبي_وتيلس_ستاندارد_ويدث_يموجي` | `gitmopy.utils.standard_width_emoji` | دالة |
| `جيتموبي_وتيلس_ضبط_بدء_خيارات` | `gitmopy.utils.set_start_options` | دالة |
| `جيتموبي_وتيلس_فاليدات_وسير_يموجيس` | `gitmopy.utils.validate_user_emojis` | دالة |
| `جيتموبي_وتيلس_كول` | `gitmopy.utils.col` | دالة |
| `جيتموبي_وتيلس_ميساج_فروم_كوميت_قاموس` | `gitmopy.utils.message_from_commit_dict` | دالة |
