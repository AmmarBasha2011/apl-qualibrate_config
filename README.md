# مكتبة qualibrate_config للغة APL

مكتبة qualibrate_config للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `qualibrate_config`.

## التثبيت

```
عمار مكتبة تحميل qualibrate_config
```

أو من داخل مشروعك:

```apl
استورد qualibrate_config
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `qualibrate_config`، فلازم تكون متسطبة:

```
pip install qualibrate-config
```

## الكلمات اللي بتضيفها

**172 عنصراً عربياً** (الدوال: 127، الثوابت: 45).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كواليبرات_إعداد_ريسولفيرس_جلب_إعداد_قاموس` | `qualibrate_config.resolvers.get_config_dict` | دالة |
| `كواليبرات_إعداد_ريسولفيرس_جلب_إعداد_قاموس_فروم_سوباث` | `qualibrate_config.resolvers.get_config_dict_from_subpath` | دالة |
| `كواليبرات_إعداد_ريسولفيرس_جلب_إعداد_موديل` | `qualibrate_config.resolvers.get_config_model` | دالة |
| `كواليبرات_إعداد_ريسولفيرس_جلب_كواليبرات_إعداد` | `qualibrate_config.resolvers.get_qualibrate_config` | دالة |
| `كواليبرات_إعداد_ريسولفيرس_جلب_كواليبرات_إعداد_مسار` | `qualibrate_config.resolvers.get_qualibrate_config_path` | دالة |
| `كواليبرات_إعداد_ريفيرينسيس_ريسولفيرس_تشيك_سيكليس_ين_ريفيرينسيس` | `qualibrate_config.references.resolvers.check_cycles_in_references` | دالة |
| `كواليبرات_إعداد_ريفيرينسيس_ريسولفيرس_جد_ريفيرينسيس_فروم_أساس` | `qualibrate_config.references.resolvers.find_references_from_base` | دالة |
| `كواليبرات_إعداد_ريفيرينسيس_ريسولفيرس_جد_ريفيرينسيس_ين_نص` | `qualibrate_config.references.resolvers.find_references_in_str` | دالة |
| `كواليبرات_إعداد_ريفيرينسيس_ريسولفيرس_جد_كل_ريفيرينسيس` | `qualibrate_config.references.resolvers.find_all_references` | دالة |
| `كواليبرات_إعداد_ريفيرينسيس_ريسولفيرس_ريسولف_ريفيرينسيس` | `qualibrate_config.references.resolvers.resolve_references` | دالة |
| `كواليبرات_إعداد_ريفيرينسيس_ريسولفيرس_ريسولف_سينجل_عنصر` | `qualibrate_config.references.resolvers.resolve_single_item` | دالة |
| `كواليبرات_إعداد_ريفيرينسيس_ريسولفيرس_نو_دورة_ور_خطأ` | `qualibrate_config.references.resolvers.no_cycle_or_error` | دالة |
| `كواليبرات_إعداد_ريفيرينسيس_موديلس_ريفيرينك` | `qualibrate_config.references.models.Reference` | دالة |
| `كواليبرات_إعداد_ريفيرينسيس_موديلس_مسار_ويث_سولفينج_ريفيرينسيس` | `qualibrate_config.references.models.PathWithSolvingReferences` | دالة |
| `كواليبرات_إعداد_فاليداتيون_اكتب_يكسيت_ستاتوس` | `qualibrate_config.validation.WriteExitStatus` | دالة |
| `كواليبرات_إعداد_فاليداتيون_جريتير_ثان_سوبورتيد_كواليبرات_إعداد_فيرسيون_خطأ` | `qualibrate_config.validation.GreaterThanSupportedQualibrateConfigVersionError` | دالة |
| `كواليبرات_إعداد_فاليداتيون_جلب_إعداد_سولفيد_ريفيرينسيس_ور_برينت_خطأ` | `qualibrate_config.validation.get_config_solved_references_or_print_error` | دالة |
| `كواليبرات_إعداد_فاليداتيون_جلب_إعداد_موديل_ور_برينت_خطأ` | `qualibrate_config.validation.get_config_model_or_print_error` | دالة |
| `كواليبرات_إعداد_فاليداتيون_ديبريكاتيد_سوبكونفيجس_فاليداتور` | `qualibrate_config.validation.deprecated_subconfigs_validator` | دالة |
| `كواليبرات_إعداد_فاليداتيون_فاليدات_فيرسيون_اند_ميجرات_يف_نيديد` | `qualibrate_config.validation.validate_version_and_migrate_if_needed` | دالة |
| `كواليبرات_إعداد_فاليداتيون_كواليبرات_فيرسيون_فاليداتور` | `qualibrate_config.validation.qualibrate_version_validator` | دالة |
| `كواليبرات_إعداد_فاليداتيون_ينفاليد_كواليبرات_إعداد_فيرسيون` | `qualibrate_config.validation.InvalidQualibrateConfigVersion` | دالة |
| `كواليبرات_إعداد_فاليداتيون_ينفاليد_كواليبرات_إعداد_فيرسيون_خطأ` | `qualibrate_config.validation.InvalidQualibrateConfigVersionError` | دالة |
| `كواليبرات_إعداد_كلي_ديبريكاتيد_ديبريكاتيد_خيار_ديبريكاتيد_خيار` | `qualibrate_config.cli.deprecated.deprecated_option.DeprecatedOption` | دالة |
| `كواليبرات_إعداد_كلي_ديبريكاتيد_ديبريكاتيد_خيارات_كوماند_ديبريكاتيد_خيارات_كوماند` | `qualibrate_config.cli.deprecated.deprecated_options_command.DeprecatedOptionsCommand` | دالة |
| `كواليبرات_إعداد_كلي_ديبريكاتيد_ديبريكاتيد_خيارات_كوماند_ديبريكاتيد_خيارات_كوماند_ماك_بارسير` | `qualibrate_config.cli.deprecated.deprecated_options_command.DeprecatedOptionsCommand.make_parser` | دالة |
| `كواليبرات_إعداد_كلي_ديبريكاتيد_ديبريكاتيد_خيارات_كوماند_ماك_ديبريكاتيد_بروسيس` | `qualibrate_config.cli.deprecated.deprecated_options_command.make_deprecated_process` | دالة |
| `كواليبرات_إعداد_كلي_وتيلس_ديبريكاتيد_الياس` | `qualibrate_config.cli.utils.deprecated_alias` | دالة |
| `كواليبرات_إعداد_كلي_وتيلس_ديبريكاتيد_كلاس_الياس` | `qualibrate_config.cli.utils.deprecated_class_alias` | دالة |
| `كواليبرات_إعداد_كور_ابروف_برينت_إعداد` | `qualibrate_config.core.approve.print_config` | دالة |
| `كواليبرات_إعداد_كور_ابروف_برينت_اند_كونفيرم` | `qualibrate_config.core.approve.print_and_confirm` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_إنشاء_إعداد_فور_بروجيكت_فروم_ارجس` | `qualibrate_config.core.project.create.config_for_project_from_args` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_إنشاء_إعداد_فور_بروجيكت_فروم_كونتيكست` | `qualibrate_config.core.project.create.config_for_project_from_context` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_إنشاء_إنشاء_بروجيكت` | `qualibrate_config.core.project.create.create_project` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_إنشاء_إنشاء_بروجيكت_إعداد_ملف` | `qualibrate_config.core.project.create.create_project_config_file` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_إنشاء_بعد_إنشاء_بروجيكت` | `qualibrate_config.core.project.create.after_create_project` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_إنشاء_جسونباتش_إلى_قاموس` | `qualibrate_config.core.project.create.jsonpatch_to_dict` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_إنشاء_رولباك_بروجيكت_كريتيون` | `qualibrate_config.core.project.create.rollback_project_creation` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_إنشاء_فيل_بروجيكت_داتاباس` | `qualibrate_config.core.project.create.fill_project_database` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_إنشاء_فيل_بروجيكت_داتاباس_حالة` | `qualibrate_config.core.project.create.fill_project_database_state` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_إنشاء_فيل_بروجيكت_ستوراج_لوكاتيون` | `qualibrate_config.core.project.create.fill_project_storage_location` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_إنشاء_فيل_بروجيكت_كاليبراتيون_ليبراري_فولدير` | `qualibrate_config.core.project.create.fill_project_calibration_library_folder` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_إنشاء_فيل_بروجيكت_كوام_حالة_مسار` | `qualibrate_config.core.project.create.fill_project_quam_state_path` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_احذف_احذف_بروجيكت` | `qualibrate_config.core.project.delete.delete_project` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_اكتيف_جلب_اكتيف_بروجيكت` | `qualibrate_config.core.project.active.get_active_project` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_ب_قائمة_بروجيكت_حالة` | `qualibrate_config.core.project.p_list.project_stat` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_ب_قائمة_برينت_سيمبل_بروجيكتس_قائمة` | `qualibrate_config.core.project.p_list.print_simple_projects_list` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_ب_قائمة_برينت_فيربوس_بروجيكتس_قائمة` | `qualibrate_config.core.project.p_list.print_verbose_projects_list` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_ب_قائمة_فيربوس_قائمة_بروجيكتس` | `qualibrate_config.core.project.p_list.verbose_list_projects` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_ب_قائمة_قائمة_بروجيكتس` | `qualibrate_config.core.project.p_list.list_projects` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_حدّث_حدّث_بروجيكت` | `qualibrate_config.core.project.update.update_project` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_رينام_رينام_بروجيكت` | `qualibrate_config.core.project.rename.rename_project` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_سويتش_سويتش_بروجيكت` | `qualibrate_config.core.project.switch.switch_project` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_كومون_اقرأ_بروجيكت_إعداد_ملف` | `qualibrate_config.core.project.common.read_project_config_file` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_كومون_جلب_بروجيكت_فروم_كومون_إعداد` | `qualibrate_config.core.project.common.get_project_from_common_config` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_مسار_جلب_بروجيكت_إعداد_مسار` | `qualibrate_config.core.project.path.get_project_config_path` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_مسار_جلب_بروجيكت_مسار` | `qualibrate_config.core.project.path.get_project_path` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_مسار_جلب_بروجيكتس_مسار` | `qualibrate_config.core.project.path.get_projects_path` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_موديل_بروجيكت` | `qualibrate_config.core.project.model.Project` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_موديل_بروجيكت_دت_سيرياليزير` | `qualibrate_config.core.project.model.Project.dt_serializer` | دالة |
| `كواليبرات_إعداد_كور_بروجيكت_موديل_بروجيكت_فيربوس_نص` | `qualibrate_config.core.project.model.Project.verbose_str` | دالة |
| `كواليبرات_إعداد_كور_ديفاولتس_جلب_وسير_ستوراج` | `qualibrate_config.core.defaults.get_user_storage` | دالة |
| `كواليبرات_إعداد_كور_فروم_ساورسيس_جلب_إعداد_حسب_ارجس_مابينج` | `qualibrate_config.core.from_sources.get_config_by_args_mapping` | دالة |
| `كواليبرات_إعداد_كور_فروم_ساورسيس_جلب_إعداد_حسب_ارجس_مابينج_فقط_يف_باسيد` | `qualibrate_config.core.from_sources.get_config_by_args_mapping_only_if_passed` | دالة |
| `كواليبرات_إعداد_كور_فروم_ساورسيس_جلب_وبتيونال_إعداد` | `qualibrate_config.core.from_sources.get_optional_config` | دالة |
| `كواليبرات_إعداد_كور_فروم_ساورسيس_جلب_وبتيونال_إعداد_فقط_يف_باسيد` | `qualibrate_config.core.from_sources.get_optional_config_only_if_passed` | دالة |
| `كواليبرات_إعداد_كور_فروم_ساورسيس_كواليبرات_إعداد_فروم_ساورسيس` | `qualibrate_config.core.from_sources.qualibrate_config_from_sources` | دالة |
| `كواليبرات_إعداد_كور_فروم_ساورسيس_نوت_افتراضي` | `qualibrate_config.core.from_sources.not_default` | دالة |
| `كواليبرات_إعداد_كور_كواليبرات_فيرسيون_كواليبرات_سوبورتس_سينجل_باكيند` | `qualibrate_config.core.qualibrate_version.qualibrate_supports_single_backend` | دالة |
| `كواليبرات_إعداد_كور_كونتينت_اكتب_إعداد` | `qualibrate_config.core.content.write_config` | دالة |
| `كواليبرات_إعداد_كور_كونتينت_جلب_إعداد_ملف_كونتينت` | `qualibrate_config.core.content.get_config_file_content` | دالة |
| `كواليبرات_إعداد_كور_كونتينت_سيمبل_اكتب` | `qualibrate_config.core.content.simple_write` | دالة |
| `كواليبرات_إعداد_كور_كونتينت_كواليبرات_بعد_اكتب_كب` | `qualibrate_config.core.content.qualibrate_after_write_cb` | دالة |
| `كواليبرات_إعداد_كور_ميجراتيون_ميجرات_شغّل_ميجراتيونس` | `qualibrate_config.core.migration.migrate.run_migrations` | دالة |
| `كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_أساس_ميجرات_أساس` | `qualibrate_config.core.migration.migrations.base.MigrateBase` | دالة |
| `كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_أساس_ميجرات_أساس_باكوارد` | `qualibrate_config.core.migration.migrations.base.MigrateBase.backward` | دالة |
| `كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_أساس_ميجرات_أساس_فوروارد` | `qualibrate_config.core.migration.migrations.base.MigrateBase.forward` | دالة |
| `كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_1_ف_2_ميجرات` | `qualibrate_config.core.migration.migrations.v1_v2.Migrate` | دالة |
| `كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_1_ف_2_ميجرات_باكوارد` | `qualibrate_config.core.migration.migrations.v1_v2.Migrate.backward` | دالة |
| `كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_1_ف_2_ميجرات_فوروارد` | `qualibrate_config.core.migration.migrations.v1_v2.Migrate.forward` | دالة |
| `كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_2_ف_3_ميجرات` | `qualibrate_config.core.migration.migrations.v2_v3.Migrate` | دالة |
| `كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_2_ف_3_ميجرات_باكوارد` | `qualibrate_config.core.migration.migrations.v2_v3.Migrate.backward` | دالة |
| `كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_2_ف_3_ميجرات_فوروارد` | `qualibrate_config.core.migration.migrations.v2_v3.Migrate.forward` | دالة |
| `كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_3_ف_4_ميجرات` | `qualibrate_config.core.migration.migrations.v3_v4.Migrate` | دالة |
| `كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_3_ف_4_ميجرات_باكوارد` | `qualibrate_config.core.migration.migrations.v3_v4.Migrate.backward` | دالة |
| `كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_3_ف_4_ميجرات_فوروارد` | `qualibrate_config.core.migration.migrations.v3_v4.Migrate.forward` | دالة |
| `كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_4_ف_5_ميجرات` | `qualibrate_config.core.migration.migrations.v4_v5.Migrate` | دالة |
| `كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_4_ف_5_ميجرات_باكوارد` | `qualibrate_config.core.migration.migrations.v4_v5.Migrate.backward` | دالة |
| `كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_4_ف_5_ميجرات_فوروارد` | `qualibrate_config.core.migration.migrations.v4_v5.Migrate.forward` | دالة |
| `كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_5_ف_6_ميجرات` | `qualibrate_config.core.migration.migrations.v5_v6.Migrate` | دالة |
| `كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_5_ف_6_ميجرات_باكوارد` | `qualibrate_config.core.migration.migrations.v5_v6.Migrate.backward` | دالة |
| `كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_5_ف_6_ميجرات_فوروارد` | `qualibrate_config.core.migration.migrations.v5_v6.Migrate.forward` | دالة |
| `كواليبرات_إعداد_كور_ميجراتيون_وتيلس_ماك_ميجراتيونس` | `qualibrate_config.core.migration.utils.make_migrations` | دالة |
| `كواليبرات_إعداد_كور_ميجراتيون_وتيلس_ميجراتيون_ديريكتيون` | `qualibrate_config.core.migration.utils.migration_direction` | دالة |
| `كواليبرات_إعداد_كور_ميجراتيون_وتيلس_ميجراتيون_فونكتيونس` | `qualibrate_config.core.migration.utils.migration_functions` | دالة |
| `كواليبرات_إعداد_كور_وتيلس_ريكورسيف_حدّث_قاموس` | `qualibrate_config.core.utils.recursive_update_dict` | دالة |
| `كواليبرات_إعداد_كور_وتيلس_سوبورتس_ريتش_كومباريسون` | `qualibrate_config.core.utils.SupportsRichComparison` | دالة |
| `كواليبرات_إعداد_كور_وتيلس_مينماكس` | `qualibrate_config.core.utils.minmax` | دالة |
| `كواليبرات_إعداد_ملف_اقرأ_إعداد_ملف` | `qualibrate_config.file.read_config_file` | دالة |
| `كواليبرات_إعداد_ملف_جلب_إعداد_ملف` | `qualibrate_config.file.get_config_file` | دالة |
| `كواليبرات_إعداد_موديلس_أساس_إعداد_أساس_أساس_إعداد` | `qualibrate_config.models.base.config_base.BaseConfig` | دالة |
| `كواليبرات_إعداد_موديلس_أساس_إعداد_أساس_أساس_إعداد_جلب_إعداد_انوتاتيونس` | `qualibrate_config.models.base.config_base.BaseConfig.get_config_annotations` | دالة |
| `كواليبرات_إعداد_موديلس_أساس_إعداد_أساس_أساس_إعداد_سيرياليز` | `qualibrate_config.models.base.config_base.BaseConfig.serialize` | دالة |
| `كواليبرات_إعداد_موديلس_أساس_افتراضي_قيمة_افتراضي_إعداد_قيمة` | `qualibrate_config.models.base.default_value.DefaultConfigValue` | دالة |
| `كواليبرات_إعداد_موديلس_أساس_افتراضي_قيمة_افتراضي_إعداد_قيمة_قيمة` | `qualibrate_config.models.base.default_value.DefaultConfigValue.value` | دالة |
| `كواليبرات_إعداد_موديلس_أساس_مسار_سيرياليزير_مسار_سيرياليزير` | `qualibrate_config.models.base.path_serializer.PathSerializer` | دالة |
| `كواليبرات_إعداد_موديلس_أساس_مسار_سيرياليزير_مسار_سيرياليزير_سيرياليز_مسار` | `qualibrate_config.models.base.path_serializer.PathSerializer.serialize_path` | دالة |
| `كواليبرات_إعداد_موديلس_أساس_يمبورتابل_يمبورتابل` | `qualibrate_config.models.base.importable.Importable` | دالة |
| `كواليبرات_إعداد_موديلس_دب_DB_إعداد` | `qualibrate_config.models.db.DBConfig` | دالة |
| `كواليبرات_إعداد_موديلس_دب_داتاباس_حالة_إعداد` | `qualibrate_config.models.db.DatabaseStateConfig` | دالة |
| `كواليبرات_إعداد_موديلس_ريموت_سيرفيسيس_جسون_تيميلين_DB_ريموت_سيرفيك_إعداد` | `qualibrate_config.models.remote_services.JsonTimelineDBRemoteServiceConfig` | دالة |
| `كواليبرات_إعداد_موديلس_ريموت_سيرفيسيس_ريموت_سيرفيك_أساس_إعداد` | `qualibrate_config.models.remote_services.RemoteServiceBaseConfig` | دالة |
| `كواليبرات_إعداد_موديلس_ريموت_سيرفيسيس_ريموت_سيرفيك_أساس_إعداد_ادريس_ويث_روت` | `qualibrate_config.models.remote_services.RemoteServiceBaseConfig.address_with_root` | دالة |
| `كواليبرات_إعداد_موديلس_ريموت_سيرفيسيس_سباون_سيرفيك_أساس_إعداد` | `qualibrate_config.models.remote_services.SpawnServiceBaseConfig` | دالة |
| `كواليبرات_إعداد_موديلس_ريموت_سيرفيسيس_كوا_داشبورد_سوب_سيرفيك_إعداد` | `qualibrate_config.models.remote_services.QuaDashboardSubServiceConfig` | دالة |
| `كواليبرات_إعداد_موديلس_ريموت_سيرفيسيس_كواليبرات_اب_سوب_سيرفيك_إعداد` | `qualibrate_config.models.remote_services.QualibrateAppSubServiceConfig` | دالة |
| `كواليبرات_إعداد_موديلس_ريموت_سيرفيسيس_كواليبرات_رونير_ريموت_سيرفيك_إعداد` | `qualibrate_config.models.remote_services.QualibrateRunnerRemoteServiceConfig` | دالة |
| `كواليبرات_إعداد_موديلس_ريموت_سيرفيسيس_كواليبرات_رونير_ريموت_سيرفيك_إعداد_ادريس_ويث_روت` | `qualibrate_config.models.remote_services.QualibrateRunnerRemoteServiceConfig.address_with_root` | دالة |
| `كواليبرات_إعداد_موديلس_ريموت_سيرفيسيس_كواليبرات_رونير_سوب_سيرفيك_إعداد` | `qualibrate_config.models.remote_services.QualibrateRunnerSubServiceConfig` | دالة |
| `كواليبرات_إعداد_موديلس_ستوراج_ستوراج_إعداد` | `qualibrate_config.models.storage.StorageConfig` | دالة |
| `كواليبرات_إعداد_موديلس_ستوراج_نوع_ستوراج_نوع` | `qualibrate_config.models.storage_type.StorageType` | دالة |
| `كواليبرات_إعداد_موديلس_ق_اب_جلب_افتراضي_ستاتيك_مسار` | `qualibrate_config.models.q_app.get_default_static_path` | دالة |
| `كواليبرات_إعداد_موديلس_ق_اب_كواليبرات_اب_إعداد` | `qualibrate_config.models.q_app.QualibrateAppConfig` | دالة |
| `كواليبرات_إعداد_موديلس_كاليبراتيون_ليبراري_كاليبراتيون_ليبراري_إعداد` | `qualibrate_config.models.calibration_library.CalibrationLibraryConfig` | دالة |
| `كواليبرات_إعداد_موديلس_كواليبرات_كواليبرات_إعداد` | `qualibrate_config.models.qualibrate.QualibrateConfig` | دالة |
| `كواليبرات_إعداد_موديلس_كواليبرات_كواليبرات_توب_ليفيل_إعداد` | `qualibrate_config.models.qualibrate.QualibrateTopLevelConfig` | دالة |
| `كواليبرات_إعداد_موديلس_كومبوسيت_كواليبرات_كومبوسيت_إعداد` | `qualibrate_config.models.composite.QualibrateCompositeConfig` | دالة |
| `كواليبرات_إعداد_ريسولفيرس_إعداد_PATH_ENV_NAME` | `qualibrate_config.resolvers.CONFIG_PATH_ENV_NAME` | ثابت |
| `كواليبرات_إعداد_ريسولفيرس_افتراضي_إعداد_فيلينام` | `qualibrate_config.resolvers.DEFAULT_CONFIG_FILENAME` | ثابت |
| `كواليبرات_إعداد_ريفيرينسيس_ريسولفيرس_تيمبلات_START` | `qualibrate_config.references.resolvers.TEMPLATE_START` | ثابت |
| `كواليبرات_إعداد_فارس_QUAM_STATE_PATH_إعداد_KEY` | `qualibrate_config.vars.QUAM_STATE_PATH_CONFIG_KEY` | ثابت |
| `كواليبرات_إعداد_فارس_QUAM_إعداد_KEY` | `qualibrate_config.vars.QUAM_CONFIG_KEY` | ثابت |
| `كواليبرات_إعداد_فارس_إعداد_PATH_ENV_NAME` | `qualibrate_config.vars.CONFIG_PATH_ENV_NAME` | ثابت |
| `كواليبرات_إعداد_فارس_افتراضي_إعداد_فيلينام` | `qualibrate_config.vars.DEFAULT_CONFIG_FILENAME` | ثابت |
| `كواليبرات_إعداد_فارس_كواليبرات_إعداد_KEY` | `qualibrate_config.vars.QUALIBRATE_CONFIG_KEY` | ثابت |
| `كواليبرات_إعداد_فاليداتيون_سوجيست_MSG` | `qualibrate_config.validation.SUGGEST_MSG` | ثابت |
| `كواليبرات_إعداد_فاليداتيون_كواليبرات_إعداد_KEY` | `qualibrate_config.validation.QUALIBRATE_CONFIG_KEY` | ثابت |
| `كواليبرات_إعداد_كلي_إعداد_QUAM_STATE_PATH_HELP` | `qualibrate_config.cli.config.QUAM_STATE_PATH_HELP` | ثابت |
| `كواليبرات_إعداد_كلي_إعداد_QUAM_STATE_PATH_إعداد_KEY` | `qualibrate_config.cli.config.QUAM_STATE_PATH_CONFIG_KEY` | ثابت |
| `كواليبرات_إعداد_كلي_إعداد_QUAM_إعداد_KEY` | `qualibrate_config.cli.config.QUAM_CONFIG_KEY` | ثابت |
| `كواليبرات_إعداد_كلي_إعداد_إعداد_PATH_HELP` | `qualibrate_config.cli.config.CONFIG_PATH_HELP` | ثابت |
| `كواليبرات_إعداد_كلي_إعداد_ستوراج_لوكاتيون_HELP` | `qualibrate_config.cli.config.STORAGE_LOCATION_HELP` | ثابت |
| `كواليبرات_إعداد_كلي_إعداد_سينجل_باكيند_ديبريكاتيون_MSG` | `qualibrate_config.cli.config.SINGLE_BACKEND_DEPRECATION_MSG` | ثابت |
| `كواليبرات_إعداد_كلي_إعداد_كاليبراتيون_ليبراري_فولدير_HELP` | `qualibrate_config.cli.config.CALIBRATION_LIBRARY_FOLDER_HELP` | ثابت |
| `كواليبرات_إعداد_كلي_إعداد_كواليبرات_إعداد_KEY` | `qualibrate_config.cli.config.QUALIBRATE_CONFIG_KEY` | ثابت |
| `كواليبرات_إعداد_كلي_بروجيكت_كوماندس_إنشاء_QUAM_STATE_PATH_HELP` | `qualibrate_config.cli.project.commands.create.QUAM_STATE_PATH_HELP` | ثابت |
| `كواليبرات_إعداد_كلي_بروجيكت_كوماندس_إنشاء_إعداد_PATH_HELP` | `qualibrate_config.cli.project.commands.create.CONFIG_PATH_HELP` | ثابت |
| `كواليبرات_إعداد_كلي_بروجيكت_كوماندس_إنشاء_ستوراج_لوكاتيون_HELP` | `qualibrate_config.cli.project.commands.create.STORAGE_LOCATION_HELP` | ثابت |
| `كواليبرات_إعداد_كلي_بروجيكت_كوماندس_إنشاء_كاليبراتيون_ليبراري_فولدير_HELP` | `qualibrate_config.cli.project.commands.create.CALIBRATION_LIBRARY_FOLDER_HELP` | ثابت |
| `كواليبرات_إعداد_كلي_بروجيكت_كوماندس_احذف_إعداد_PATH_HELP` | `qualibrate_config.cli.project.commands.delete.CONFIG_PATH_HELP` | ثابت |
| `كواليبرات_إعداد_كلي_بروجيكت_كوماندس_سويتش_إعداد_PATH_HELP` | `qualibrate_config.cli.project.commands.switch.CONFIG_PATH_HELP` | ثابت |
| `كواليبرات_إعداد_كلي_بروجيكت_كوماندس_قائمة_إعداد_PATH_HELP` | `qualibrate_config.cli.project.commands.list.CONFIG_PATH_HELP` | ثابت |
| `كواليبرات_إعداد_كلي_بروجيكت_كوماندس_كورينت_إعداد_PATH_HELP` | `qualibrate_config.cli.project.commands.current.CONFIG_PATH_HELP` | ثابت |
| `كواليبرات_إعداد_كلي_فارس_QUAM_STATE_PATH_HELP` | `qualibrate_config.cli.vars.QUAM_STATE_PATH_HELP` | ثابت |
| `كواليبرات_إعداد_كلي_فارس_إعداد_PATH_HELP` | `qualibrate_config.cli.vars.CONFIG_PATH_HELP` | ثابت |
| `كواليبرات_إعداد_كلي_فارس_ستوراج_لوكاتيون_HELP` | `qualibrate_config.cli.vars.STORAGE_LOCATION_HELP` | ثابت |
| `كواليبرات_إعداد_كلي_فارس_سينجل_باكيند_ديبريكاتيون_MSG` | `qualibrate_config.cli.vars.SINGLE_BACKEND_DEPRECATION_MSG` | ثابت |
| `كواليبرات_إعداد_كلي_فارس_كاليبراتيون_ليبراري_فولدير_HELP` | `qualibrate_config.cli.vars.CALIBRATION_LIBRARY_FOLDER_HELP` | ثابت |
| `كواليبرات_إعداد_كلي_ميجرات_إعداد_PATH_HELP` | `qualibrate_config.cli.migrate.CONFIG_PATH_HELP` | ثابت |
| `كواليبرات_إعداد_كور_بروجيكت_إنشاء_QUAM_STATE_PATH_إعداد_KEY` | `qualibrate_config.core.project.create.QUAM_STATE_PATH_CONFIG_KEY` | ثابت |
| `كواليبرات_إعداد_كور_بروجيكت_إنشاء_QUAM_إعداد_KEY` | `qualibrate_config.core.project.create.QUAM_CONFIG_KEY` | ثابت |
| `كواليبرات_إعداد_كور_بروجيكت_إنشاء_كواليبرات_إعداد_KEY` | `qualibrate_config.core.project.create.QUALIBRATE_CONFIG_KEY` | ثابت |
| `كواليبرات_إعداد_كور_بروجيكت_ب_قائمة_كواليبرات_إعداد_KEY` | `qualibrate_config.core.project.p_list.QUALIBRATE_CONFIG_KEY` | ثابت |
| `كواليبرات_إعداد_كور_بروجيكت_سويتش_كواليبرات_إعداد_KEY` | `qualibrate_config.core.project.switch.QUALIBRATE_CONFIG_KEY` | ثابت |
| `كواليبرات_إعداد_كور_بروجيكت_كومون_كواليبرات_إعداد_KEY` | `qualibrate_config.core.project.common.QUALIBRATE_CONFIG_KEY` | ثابت |
| `كواليبرات_إعداد_كور_بروجيكت_مسار_افتراضي_إعداد_فيلينام` | `qualibrate_config.core.project.path.DEFAULT_CONFIG_FILENAME` | ثابت |
| `كواليبرات_إعداد_كور_ديفاولتس_كواليبرات_إعداد_KEY` | `qualibrate_config.core.defaults.QUALIBRATE_CONFIG_KEY` | ثابت |
| `كواليبرات_إعداد_كور_ميجراتيون_ميجرات_كواليبرات_إعداد_KEY` | `qualibrate_config.core.migration.migrate.QUALIBRATE_CONFIG_KEY` | ثابت |
| `كواليبرات_إعداد_ملف_افتراضي_إعداد_فيلينام` | `qualibrate_config.file.DEFAULT_CONFIG_FILENAME` | ثابت |
| `كواليبرات_إعداد_ملف_كواليبرات_إعداد_KEY` | `qualibrate_config.file.QUALIBRATE_CONFIG_KEY` | ثابت |
| `كواليبرات_إعداد_موديلس_أساس_إعداد_أساس_تيمبلات_START` | `qualibrate_config.models.base.config_base.TEMPLATE_START` | ثابت |
| `كواليبرات_إعداد_موديلس_أساس_مسار_سيرياليزير_تيمبلات_START` | `qualibrate_config.models.base.path_serializer.TEMPLATE_START` | ثابت |
