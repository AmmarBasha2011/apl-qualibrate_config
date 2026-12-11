"""مولّد تلقائياً — مكتبة qualibrate_config لـ APL.

مكتبة qualibrate_config للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qualibrate_config، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QUALIBRATE_CONFIG_FUNCS = {
    "كواليبرات_إعداد_ريسولفيرس_جلب_إعداد_قاموس": "qualibrate_config.resolvers.get_config_dict",
    "كواليبرات_إعداد_ريسولفيرس_جلب_إعداد_قاموس_فروم_سوباث": "qualibrate_config.resolvers.get_config_dict_from_subpath",
    "كواليبرات_إعداد_ريسولفيرس_جلب_إعداد_موديل": "qualibrate_config.resolvers.get_config_model",
    "كواليبرات_إعداد_ريسولفيرس_جلب_كواليبرات_إعداد": "qualibrate_config.resolvers.get_qualibrate_config",
    "كواليبرات_إعداد_ريسولفيرس_جلب_كواليبرات_إعداد_مسار": "qualibrate_config.resolvers.get_qualibrate_config_path",
    "كواليبرات_إعداد_ريفيرينسيس_ريسولفيرس_تشيك_سيكليس_ين_ريفيرينسيس": "qualibrate_config.references.resolvers.check_cycles_in_references",
    "كواليبرات_إعداد_ريفيرينسيس_ريسولفيرس_جد_ريفيرينسيس_فروم_أساس": "qualibrate_config.references.resolvers.find_references_from_base",
    "كواليبرات_إعداد_ريفيرينسيس_ريسولفيرس_جد_ريفيرينسيس_ين_نص": "qualibrate_config.references.resolvers.find_references_in_str",
    "كواليبرات_إعداد_ريفيرينسيس_ريسولفيرس_جد_كل_ريفيرينسيس": "qualibrate_config.references.resolvers.find_all_references",
    "كواليبرات_إعداد_ريفيرينسيس_ريسولفيرس_ريسولف_ريفيرينسيس": "qualibrate_config.references.resolvers.resolve_references",
    "كواليبرات_إعداد_ريفيرينسيس_ريسولفيرس_ريسولف_سينجل_عنصر": "qualibrate_config.references.resolvers.resolve_single_item",
    "كواليبرات_إعداد_ريفيرينسيس_ريسولفيرس_نو_دورة_ور_خطأ": "qualibrate_config.references.resolvers.no_cycle_or_error",
    "كواليبرات_إعداد_ريفيرينسيس_موديلس_ريفيرينك": "qualibrate_config.references.models.Reference",
    "كواليبرات_إعداد_ريفيرينسيس_موديلس_مسار_ويث_سولفينج_ريفيرينسيس": "qualibrate_config.references.models.PathWithSolvingReferences",
    "كواليبرات_إعداد_فاليداتيون_اكتب_يكسيت_ستاتوس": "qualibrate_config.validation.WriteExitStatus",
    "كواليبرات_إعداد_فاليداتيون_جريتير_ثان_سوبورتيد_كواليبرات_إعداد_فيرسيون_خطأ": "qualibrate_config.validation.GreaterThanSupportedQualibrateConfigVersionError",
    "كواليبرات_إعداد_فاليداتيون_جلب_إعداد_سولفيد_ريفيرينسيس_ور_برينت_خطأ": "qualibrate_config.validation.get_config_solved_references_or_print_error",
    "كواليبرات_إعداد_فاليداتيون_جلب_إعداد_موديل_ور_برينت_خطأ": "qualibrate_config.validation.get_config_model_or_print_error",
    "كواليبرات_إعداد_فاليداتيون_ديبريكاتيد_سوبكونفيجس_فاليداتور": "qualibrate_config.validation.deprecated_subconfigs_validator",
    "كواليبرات_إعداد_فاليداتيون_فاليدات_فيرسيون_اند_ميجرات_يف_نيديد": "qualibrate_config.validation.validate_version_and_migrate_if_needed",
    "كواليبرات_إعداد_فاليداتيون_كواليبرات_فيرسيون_فاليداتور": "qualibrate_config.validation.qualibrate_version_validator",
    "كواليبرات_إعداد_فاليداتيون_ينفاليد_كواليبرات_إعداد_فيرسيون": "qualibrate_config.validation.InvalidQualibrateConfigVersion",
    "كواليبرات_إعداد_فاليداتيون_ينفاليد_كواليبرات_إعداد_فيرسيون_خطأ": "qualibrate_config.validation.InvalidQualibrateConfigVersionError",
    "كواليبرات_إعداد_كلي_ديبريكاتيد_ديبريكاتيد_خيار_ديبريكاتيد_خيار": "qualibrate_config.cli.deprecated.deprecated_option.DeprecatedOption",
    "كواليبرات_إعداد_كلي_ديبريكاتيد_ديبريكاتيد_خيارات_كوماند_ديبريكاتيد_خيارات_كوماند": "qualibrate_config.cli.deprecated.deprecated_options_command.DeprecatedOptionsCommand",
    "كواليبرات_إعداد_كلي_ديبريكاتيد_ديبريكاتيد_خيارات_كوماند_ديبريكاتيد_خيارات_كوماند_ماك_بارسير": "qualibrate_config.cli.deprecated.deprecated_options_command.DeprecatedOptionsCommand.make_parser",
    "كواليبرات_إعداد_كلي_ديبريكاتيد_ديبريكاتيد_خيارات_كوماند_ماك_ديبريكاتيد_بروسيس": "qualibrate_config.cli.deprecated.deprecated_options_command.make_deprecated_process",
    "كواليبرات_إعداد_كلي_وتيلس_ديبريكاتيد_الياس": "qualibrate_config.cli.utils.deprecated_alias",
    "كواليبرات_إعداد_كلي_وتيلس_ديبريكاتيد_كلاس_الياس": "qualibrate_config.cli.utils.deprecated_class_alias",
    "كواليبرات_إعداد_كور_ابروف_برينت_إعداد": "qualibrate_config.core.approve.print_config",
    "كواليبرات_إعداد_كور_ابروف_برينت_اند_كونفيرم": "qualibrate_config.core.approve.print_and_confirm",
    "كواليبرات_إعداد_كور_بروجيكت_إنشاء_إعداد_فور_بروجيكت_فروم_ارجس": "qualibrate_config.core.project.create.config_for_project_from_args",
    "كواليبرات_إعداد_كور_بروجيكت_إنشاء_إعداد_فور_بروجيكت_فروم_كونتيكست": "qualibrate_config.core.project.create.config_for_project_from_context",
    "كواليبرات_إعداد_كور_بروجيكت_إنشاء_إنشاء_بروجيكت": "qualibrate_config.core.project.create.create_project",
    "كواليبرات_إعداد_كور_بروجيكت_إنشاء_إنشاء_بروجيكت_إعداد_ملف": "qualibrate_config.core.project.create.create_project_config_file",
    "كواليبرات_إعداد_كور_بروجيكت_إنشاء_بعد_إنشاء_بروجيكت": "qualibrate_config.core.project.create.after_create_project",
    "كواليبرات_إعداد_كور_بروجيكت_إنشاء_جسونباتش_إلى_قاموس": "qualibrate_config.core.project.create.jsonpatch_to_dict",
    "كواليبرات_إعداد_كور_بروجيكت_إنشاء_رولباك_بروجيكت_كريتيون": "qualibrate_config.core.project.create.rollback_project_creation",
    "كواليبرات_إعداد_كور_بروجيكت_إنشاء_فيل_بروجيكت_داتاباس": "qualibrate_config.core.project.create.fill_project_database",
    "كواليبرات_إعداد_كور_بروجيكت_إنشاء_فيل_بروجيكت_داتاباس_حالة": "qualibrate_config.core.project.create.fill_project_database_state",
    "كواليبرات_إعداد_كور_بروجيكت_إنشاء_فيل_بروجيكت_ستوراج_لوكاتيون": "qualibrate_config.core.project.create.fill_project_storage_location",
    "كواليبرات_إعداد_كور_بروجيكت_إنشاء_فيل_بروجيكت_كاليبراتيون_ليبراري_فولدير": "qualibrate_config.core.project.create.fill_project_calibration_library_folder",
    "كواليبرات_إعداد_كور_بروجيكت_إنشاء_فيل_بروجيكت_كوام_حالة_مسار": "qualibrate_config.core.project.create.fill_project_quam_state_path",
    "كواليبرات_إعداد_كور_بروجيكت_احذف_احذف_بروجيكت": "qualibrate_config.core.project.delete.delete_project",
    "كواليبرات_إعداد_كور_بروجيكت_اكتيف_جلب_اكتيف_بروجيكت": "qualibrate_config.core.project.active.get_active_project",
    "كواليبرات_إعداد_كور_بروجيكت_ب_قائمة_بروجيكت_حالة": "qualibrate_config.core.project.p_list.project_stat",
    "كواليبرات_إعداد_كور_بروجيكت_ب_قائمة_برينت_سيمبل_بروجيكتس_قائمة": "qualibrate_config.core.project.p_list.print_simple_projects_list",
    "كواليبرات_إعداد_كور_بروجيكت_ب_قائمة_برينت_فيربوس_بروجيكتس_قائمة": "qualibrate_config.core.project.p_list.print_verbose_projects_list",
    "كواليبرات_إعداد_كور_بروجيكت_ب_قائمة_فيربوس_قائمة_بروجيكتس": "qualibrate_config.core.project.p_list.verbose_list_projects",
    "كواليبرات_إعداد_كور_بروجيكت_ب_قائمة_قائمة_بروجيكتس": "qualibrate_config.core.project.p_list.list_projects",
    "كواليبرات_إعداد_كور_بروجيكت_حدّث_حدّث_بروجيكت": "qualibrate_config.core.project.update.update_project",
    "كواليبرات_إعداد_كور_بروجيكت_رينام_رينام_بروجيكت": "qualibrate_config.core.project.rename.rename_project",
    "كواليبرات_إعداد_كور_بروجيكت_سويتش_سويتش_بروجيكت": "qualibrate_config.core.project.switch.switch_project",
    "كواليبرات_إعداد_كور_بروجيكت_كومون_اقرأ_بروجيكت_إعداد_ملف": "qualibrate_config.core.project.common.read_project_config_file",
    "كواليبرات_إعداد_كور_بروجيكت_كومون_جلب_بروجيكت_فروم_كومون_إعداد": "qualibrate_config.core.project.common.get_project_from_common_config",
    "كواليبرات_إعداد_كور_بروجيكت_مسار_جلب_بروجيكت_إعداد_مسار": "qualibrate_config.core.project.path.get_project_config_path",
    "كواليبرات_إعداد_كور_بروجيكت_مسار_جلب_بروجيكت_مسار": "qualibrate_config.core.project.path.get_project_path",
    "كواليبرات_إعداد_كور_بروجيكت_مسار_جلب_بروجيكتس_مسار": "qualibrate_config.core.project.path.get_projects_path",
    "كواليبرات_إعداد_كور_بروجيكت_موديل_بروجيكت": "qualibrate_config.core.project.model.Project",
    "كواليبرات_إعداد_كور_بروجيكت_موديل_بروجيكت_دت_سيرياليزير": "qualibrate_config.core.project.model.Project.dt_serializer",
    "كواليبرات_إعداد_كور_بروجيكت_موديل_بروجيكت_فيربوس_نص": "qualibrate_config.core.project.model.Project.verbose_str",
    "كواليبرات_إعداد_كور_ديفاولتس_جلب_وسير_ستوراج": "qualibrate_config.core.defaults.get_user_storage",
    "كواليبرات_إعداد_كور_فروم_ساورسيس_جلب_إعداد_حسب_ارجس_مابينج": "qualibrate_config.core.from_sources.get_config_by_args_mapping",
    "كواليبرات_إعداد_كور_فروم_ساورسيس_جلب_إعداد_حسب_ارجس_مابينج_فقط_يف_باسيد": "qualibrate_config.core.from_sources.get_config_by_args_mapping_only_if_passed",
    "كواليبرات_إعداد_كور_فروم_ساورسيس_جلب_وبتيونال_إعداد": "qualibrate_config.core.from_sources.get_optional_config",
    "كواليبرات_إعداد_كور_فروم_ساورسيس_جلب_وبتيونال_إعداد_فقط_يف_باسيد": "qualibrate_config.core.from_sources.get_optional_config_only_if_passed",
    "كواليبرات_إعداد_كور_فروم_ساورسيس_كواليبرات_إعداد_فروم_ساورسيس": "qualibrate_config.core.from_sources.qualibrate_config_from_sources",
    "كواليبرات_إعداد_كور_فروم_ساورسيس_نوت_افتراضي": "qualibrate_config.core.from_sources.not_default",
    "كواليبرات_إعداد_كور_كواليبرات_فيرسيون_كواليبرات_سوبورتس_سينجل_باكيند": "qualibrate_config.core.qualibrate_version.qualibrate_supports_single_backend",
    "كواليبرات_إعداد_كور_كونتينت_اكتب_إعداد": "qualibrate_config.core.content.write_config",
    "كواليبرات_إعداد_كور_كونتينت_جلب_إعداد_ملف_كونتينت": "qualibrate_config.core.content.get_config_file_content",
    "كواليبرات_إعداد_كور_كونتينت_سيمبل_اكتب": "qualibrate_config.core.content.simple_write",
    "كواليبرات_إعداد_كور_كونتينت_كواليبرات_بعد_اكتب_كب": "qualibrate_config.core.content.qualibrate_after_write_cb",
    "كواليبرات_إعداد_كور_ميجراتيون_ميجرات_شغّل_ميجراتيونس": "qualibrate_config.core.migration.migrate.run_migrations",
    "كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_أساس_ميجرات_أساس": "qualibrate_config.core.migration.migrations.base.MigrateBase",
    "كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_أساس_ميجرات_أساس_باكوارد": "qualibrate_config.core.migration.migrations.base.MigrateBase.backward",
    "كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_أساس_ميجرات_أساس_فوروارد": "qualibrate_config.core.migration.migrations.base.MigrateBase.forward",
    "كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_1_ف_2_ميجرات": "qualibrate_config.core.migration.migrations.v1_v2.Migrate",
    "كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_1_ف_2_ميجرات_باكوارد": "qualibrate_config.core.migration.migrations.v1_v2.Migrate.backward",
    "كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_1_ف_2_ميجرات_فوروارد": "qualibrate_config.core.migration.migrations.v1_v2.Migrate.forward",
    "كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_2_ف_3_ميجرات": "qualibrate_config.core.migration.migrations.v2_v3.Migrate",
    "كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_2_ف_3_ميجرات_باكوارد": "qualibrate_config.core.migration.migrations.v2_v3.Migrate.backward",
    "كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_2_ف_3_ميجرات_فوروارد": "qualibrate_config.core.migration.migrations.v2_v3.Migrate.forward",
    "كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_3_ف_4_ميجرات": "qualibrate_config.core.migration.migrations.v3_v4.Migrate",
    "كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_3_ف_4_ميجرات_باكوارد": "qualibrate_config.core.migration.migrations.v3_v4.Migrate.backward",
    "كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_3_ف_4_ميجرات_فوروارد": "qualibrate_config.core.migration.migrations.v3_v4.Migrate.forward",
    "كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_4_ف_5_ميجرات": "qualibrate_config.core.migration.migrations.v4_v5.Migrate",
    "كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_4_ف_5_ميجرات_باكوارد": "qualibrate_config.core.migration.migrations.v4_v5.Migrate.backward",
    "كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_4_ف_5_ميجرات_فوروارد": "qualibrate_config.core.migration.migrations.v4_v5.Migrate.forward",
    "كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_5_ف_6_ميجرات": "qualibrate_config.core.migration.migrations.v5_v6.Migrate",
    "كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_5_ف_6_ميجرات_باكوارد": "qualibrate_config.core.migration.migrations.v5_v6.Migrate.backward",
    "كواليبرات_إعداد_كور_ميجراتيون_ميجراتيونس_ف_5_ف_6_ميجرات_فوروارد": "qualibrate_config.core.migration.migrations.v5_v6.Migrate.forward",
    "كواليبرات_إعداد_كور_ميجراتيون_وتيلس_ماك_ميجراتيونس": "qualibrate_config.core.migration.utils.make_migrations",
    "كواليبرات_إعداد_كور_ميجراتيون_وتيلس_ميجراتيون_ديريكتيون": "qualibrate_config.core.migration.utils.migration_direction",
    "كواليبرات_إعداد_كور_ميجراتيون_وتيلس_ميجراتيون_فونكتيونس": "qualibrate_config.core.migration.utils.migration_functions",
    "كواليبرات_إعداد_كور_وتيلس_ريكورسيف_حدّث_قاموس": "qualibrate_config.core.utils.recursive_update_dict",
    "كواليبرات_إعداد_كور_وتيلس_سوبورتس_ريتش_كومباريسون": "qualibrate_config.core.utils.SupportsRichComparison",
    "كواليبرات_إعداد_كور_وتيلس_مينماكس": "qualibrate_config.core.utils.minmax",
    "كواليبرات_إعداد_ملف_اقرأ_إعداد_ملف": "qualibrate_config.file.read_config_file",
    "كواليبرات_إعداد_ملف_جلب_إعداد_ملف": "qualibrate_config.file.get_config_file",
    "كواليبرات_إعداد_موديلس_أساس_إعداد_أساس_أساس_إعداد": "qualibrate_config.models.base.config_base.BaseConfig",
    "كواليبرات_إعداد_موديلس_أساس_إعداد_أساس_أساس_إعداد_جلب_إعداد_انوتاتيونس": "qualibrate_config.models.base.config_base.BaseConfig.get_config_annotations",
    "كواليبرات_إعداد_موديلس_أساس_إعداد_أساس_أساس_إعداد_سيرياليز": "qualibrate_config.models.base.config_base.BaseConfig.serialize",
    "كواليبرات_إعداد_موديلس_أساس_افتراضي_قيمة_افتراضي_إعداد_قيمة": "qualibrate_config.models.base.default_value.DefaultConfigValue",
    "كواليبرات_إعداد_موديلس_أساس_افتراضي_قيمة_افتراضي_إعداد_قيمة_قيمة": "qualibrate_config.models.base.default_value.DefaultConfigValue.value",
    "كواليبرات_إعداد_موديلس_أساس_مسار_سيرياليزير_مسار_سيرياليزير": "qualibrate_config.models.base.path_serializer.PathSerializer",
    "كواليبرات_إعداد_موديلس_أساس_مسار_سيرياليزير_مسار_سيرياليزير_سيرياليز_مسار": "qualibrate_config.models.base.path_serializer.PathSerializer.serialize_path",
    "كواليبرات_إعداد_موديلس_أساس_يمبورتابل_يمبورتابل": "qualibrate_config.models.base.importable.Importable",
    "كواليبرات_إعداد_موديلس_دب_DB_إعداد": "qualibrate_config.models.db.DBConfig",
    "كواليبرات_إعداد_موديلس_دب_داتاباس_حالة_إعداد": "qualibrate_config.models.db.DatabaseStateConfig",
    "كواليبرات_إعداد_موديلس_ريموت_سيرفيسيس_جسون_تيميلين_DB_ريموت_سيرفيك_إعداد": "qualibrate_config.models.remote_services.JsonTimelineDBRemoteServiceConfig",
    "كواليبرات_إعداد_موديلس_ريموت_سيرفيسيس_ريموت_سيرفيك_أساس_إعداد": "qualibrate_config.models.remote_services.RemoteServiceBaseConfig",
    "كواليبرات_إعداد_موديلس_ريموت_سيرفيسيس_ريموت_سيرفيك_أساس_إعداد_ادريس_ويث_روت": "qualibrate_config.models.remote_services.RemoteServiceBaseConfig.address_with_root",
    "كواليبرات_إعداد_موديلس_ريموت_سيرفيسيس_سباون_سيرفيك_أساس_إعداد": "qualibrate_config.models.remote_services.SpawnServiceBaseConfig",
    "كواليبرات_إعداد_موديلس_ريموت_سيرفيسيس_كوا_داشبورد_سوب_سيرفيك_إعداد": "qualibrate_config.models.remote_services.QuaDashboardSubServiceConfig",
    "كواليبرات_إعداد_موديلس_ريموت_سيرفيسيس_كواليبرات_اب_سوب_سيرفيك_إعداد": "qualibrate_config.models.remote_services.QualibrateAppSubServiceConfig",
    "كواليبرات_إعداد_موديلس_ريموت_سيرفيسيس_كواليبرات_رونير_ريموت_سيرفيك_إعداد": "qualibrate_config.models.remote_services.QualibrateRunnerRemoteServiceConfig",
    "كواليبرات_إعداد_موديلس_ريموت_سيرفيسيس_كواليبرات_رونير_ريموت_سيرفيك_إعداد_ادريس_ويث_روت": "qualibrate_config.models.remote_services.QualibrateRunnerRemoteServiceConfig.address_with_root",
    "كواليبرات_إعداد_موديلس_ريموت_سيرفيسيس_كواليبرات_رونير_سوب_سيرفيك_إعداد": "qualibrate_config.models.remote_services.QualibrateRunnerSubServiceConfig",
    "كواليبرات_إعداد_موديلس_ستوراج_ستوراج_إعداد": "qualibrate_config.models.storage.StorageConfig",
    "كواليبرات_إعداد_موديلس_ستوراج_نوع_ستوراج_نوع": "qualibrate_config.models.storage_type.StorageType",
    "كواليبرات_إعداد_موديلس_ق_اب_جلب_افتراضي_ستاتيك_مسار": "qualibrate_config.models.q_app.get_default_static_path",
    "كواليبرات_إعداد_موديلس_ق_اب_كواليبرات_اب_إعداد": "qualibrate_config.models.q_app.QualibrateAppConfig",
    "كواليبرات_إعداد_موديلس_كاليبراتيون_ليبراري_كاليبراتيون_ليبراري_إعداد": "qualibrate_config.models.calibration_library.CalibrationLibraryConfig",
    "كواليبرات_إعداد_موديلس_كواليبرات_كواليبرات_إعداد": "qualibrate_config.models.qualibrate.QualibrateConfig",
    "كواليبرات_إعداد_موديلس_كواليبرات_كواليبرات_توب_ليفيل_إعداد": "qualibrate_config.models.qualibrate.QualibrateTopLevelConfig",
    "كواليبرات_إعداد_موديلس_كومبوسيت_كواليبرات_كومبوسيت_إعداد": "qualibrate_config.models.composite.QualibrateCompositeConfig",
}

QUALIBRATE_CONFIG_CONSTS = {
    "كواليبرات_إعداد_ريسولفيرس_إعداد_PATH_ENV_NAME": "qualibrate_config.resolvers.CONFIG_PATH_ENV_NAME",
    "كواليبرات_إعداد_ريسولفيرس_افتراضي_إعداد_فيلينام": "qualibrate_config.resolvers.DEFAULT_CONFIG_FILENAME",
    "كواليبرات_إعداد_ريفيرينسيس_ريسولفيرس_تيمبلات_START": "qualibrate_config.references.resolvers.TEMPLATE_START",
    "كواليبرات_إعداد_فارس_QUAM_STATE_PATH_إعداد_KEY": "qualibrate_config.vars.QUAM_STATE_PATH_CONFIG_KEY",
    "كواليبرات_إعداد_فارس_QUAM_إعداد_KEY": "qualibrate_config.vars.QUAM_CONFIG_KEY",
    "كواليبرات_إعداد_فارس_إعداد_PATH_ENV_NAME": "qualibrate_config.vars.CONFIG_PATH_ENV_NAME",
    "كواليبرات_إعداد_فارس_افتراضي_إعداد_فيلينام": "qualibrate_config.vars.DEFAULT_CONFIG_FILENAME",
    "كواليبرات_إعداد_فارس_كواليبرات_إعداد_KEY": "qualibrate_config.vars.QUALIBRATE_CONFIG_KEY",
    "كواليبرات_إعداد_فاليداتيون_سوجيست_MSG": "qualibrate_config.validation.SUGGEST_MSG",
    "كواليبرات_إعداد_فاليداتيون_كواليبرات_إعداد_KEY": "qualibrate_config.validation.QUALIBRATE_CONFIG_KEY",
    "كواليبرات_إعداد_كلي_إعداد_QUAM_STATE_PATH_HELP": "qualibrate_config.cli.config.QUAM_STATE_PATH_HELP",
    "كواليبرات_إعداد_كلي_إعداد_QUAM_STATE_PATH_إعداد_KEY": "qualibrate_config.cli.config.QUAM_STATE_PATH_CONFIG_KEY",
    "كواليبرات_إعداد_كلي_إعداد_QUAM_إعداد_KEY": "qualibrate_config.cli.config.QUAM_CONFIG_KEY",
    "كواليبرات_إعداد_كلي_إعداد_إعداد_PATH_HELP": "qualibrate_config.cli.config.CONFIG_PATH_HELP",
    "كواليبرات_إعداد_كلي_إعداد_ستوراج_لوكاتيون_HELP": "qualibrate_config.cli.config.STORAGE_LOCATION_HELP",
    "كواليبرات_إعداد_كلي_إعداد_سينجل_باكيند_ديبريكاتيون_MSG": "qualibrate_config.cli.config.SINGLE_BACKEND_DEPRECATION_MSG",
    "كواليبرات_إعداد_كلي_إعداد_كاليبراتيون_ليبراري_فولدير_HELP": "qualibrate_config.cli.config.CALIBRATION_LIBRARY_FOLDER_HELP",
    "كواليبرات_إعداد_كلي_إعداد_كواليبرات_إعداد_KEY": "qualibrate_config.cli.config.QUALIBRATE_CONFIG_KEY",
    "كواليبرات_إعداد_كلي_بروجيكت_كوماندس_إنشاء_QUAM_STATE_PATH_HELP": "qualibrate_config.cli.project.commands.create.QUAM_STATE_PATH_HELP",
    "كواليبرات_إعداد_كلي_بروجيكت_كوماندس_إنشاء_إعداد_PATH_HELP": "qualibrate_config.cli.project.commands.create.CONFIG_PATH_HELP",
    "كواليبرات_إعداد_كلي_بروجيكت_كوماندس_إنشاء_ستوراج_لوكاتيون_HELP": "qualibrate_config.cli.project.commands.create.STORAGE_LOCATION_HELP",
    "كواليبرات_إعداد_كلي_بروجيكت_كوماندس_إنشاء_كاليبراتيون_ليبراري_فولدير_HELP": "qualibrate_config.cli.project.commands.create.CALIBRATION_LIBRARY_FOLDER_HELP",
    "كواليبرات_إعداد_كلي_بروجيكت_كوماندس_احذف_إعداد_PATH_HELP": "qualibrate_config.cli.project.commands.delete.CONFIG_PATH_HELP",
    "كواليبرات_إعداد_كلي_بروجيكت_كوماندس_سويتش_إعداد_PATH_HELP": "qualibrate_config.cli.project.commands.switch.CONFIG_PATH_HELP",
    "كواليبرات_إعداد_كلي_بروجيكت_كوماندس_قائمة_إعداد_PATH_HELP": "qualibrate_config.cli.project.commands.list.CONFIG_PATH_HELP",
    "كواليبرات_إعداد_كلي_بروجيكت_كوماندس_كورينت_إعداد_PATH_HELP": "qualibrate_config.cli.project.commands.current.CONFIG_PATH_HELP",
    "كواليبرات_إعداد_كلي_فارس_QUAM_STATE_PATH_HELP": "qualibrate_config.cli.vars.QUAM_STATE_PATH_HELP",
    "كواليبرات_إعداد_كلي_فارس_إعداد_PATH_HELP": "qualibrate_config.cli.vars.CONFIG_PATH_HELP",
    "كواليبرات_إعداد_كلي_فارس_ستوراج_لوكاتيون_HELP": "qualibrate_config.cli.vars.STORAGE_LOCATION_HELP",
    "كواليبرات_إعداد_كلي_فارس_سينجل_باكيند_ديبريكاتيون_MSG": "qualibrate_config.cli.vars.SINGLE_BACKEND_DEPRECATION_MSG",
    "كواليبرات_إعداد_كلي_فارس_كاليبراتيون_ليبراري_فولدير_HELP": "qualibrate_config.cli.vars.CALIBRATION_LIBRARY_FOLDER_HELP",
    "كواليبرات_إعداد_كلي_ميجرات_إعداد_PATH_HELP": "qualibrate_config.cli.migrate.CONFIG_PATH_HELP",
    "كواليبرات_إعداد_كور_بروجيكت_إنشاء_QUAM_STATE_PATH_إعداد_KEY": "qualibrate_config.core.project.create.QUAM_STATE_PATH_CONFIG_KEY",
    "كواليبرات_إعداد_كور_بروجيكت_إنشاء_QUAM_إعداد_KEY": "qualibrate_config.core.project.create.QUAM_CONFIG_KEY",
    "كواليبرات_إعداد_كور_بروجيكت_إنشاء_كواليبرات_إعداد_KEY": "qualibrate_config.core.project.create.QUALIBRATE_CONFIG_KEY",
    "كواليبرات_إعداد_كور_بروجيكت_ب_قائمة_كواليبرات_إعداد_KEY": "qualibrate_config.core.project.p_list.QUALIBRATE_CONFIG_KEY",
    "كواليبرات_إعداد_كور_بروجيكت_سويتش_كواليبرات_إعداد_KEY": "qualibrate_config.core.project.switch.QUALIBRATE_CONFIG_KEY",
    "كواليبرات_إعداد_كور_بروجيكت_كومون_كواليبرات_إعداد_KEY": "qualibrate_config.core.project.common.QUALIBRATE_CONFIG_KEY",
    "كواليبرات_إعداد_كور_بروجيكت_مسار_افتراضي_إعداد_فيلينام": "qualibrate_config.core.project.path.DEFAULT_CONFIG_FILENAME",
    "كواليبرات_إعداد_كور_ديفاولتس_كواليبرات_إعداد_KEY": "qualibrate_config.core.defaults.QUALIBRATE_CONFIG_KEY",
    "كواليبرات_إعداد_كور_ميجراتيون_ميجرات_كواليبرات_إعداد_KEY": "qualibrate_config.core.migration.migrate.QUALIBRATE_CONFIG_KEY",
    "كواليبرات_إعداد_ملف_افتراضي_إعداد_فيلينام": "qualibrate_config.file.DEFAULT_CONFIG_FILENAME",
    "كواليبرات_إعداد_ملف_كواليبرات_إعداد_KEY": "qualibrate_config.file.QUALIBRATE_CONFIG_KEY",
    "كواليبرات_إعداد_موديلس_أساس_إعداد_أساس_تيمبلات_START": "qualibrate_config.models.base.config_base.TEMPLATE_START",
    "كواليبرات_إعداد_موديلس_أساس_مسار_سيرياليزير_تيمبلات_START": "qualibrate_config.models.base.path_serializer.TEMPLATE_START",
}

IMPORT_MODULES = ['qualibrate_config', 'qualibrate_config.cli.config', 'qualibrate_config.cli.deprecated.deprecated_option', 'qualibrate_config.cli.deprecated.deprecated_options_command', 'qualibrate_config.cli.migrate', 'qualibrate_config.cli.project.commands.create', 'qualibrate_config.cli.project.commands.current', 'qualibrate_config.cli.project.commands.delete', 'qualibrate_config.cli.project.commands.list', 'qualibrate_config.cli.project.commands.switch', 'qualibrate_config.cli.utils', 'qualibrate_config.cli.vars', 'qualibrate_config.core.approve', 'qualibrate_config.core.content', 'qualibrate_config.core.defaults', 'qualibrate_config.core.from_sources', 'qualibrate_config.core.migration.migrate', 'qualibrate_config.core.migration.migrations.base', 'qualibrate_config.core.migration.migrations.v1_v2', 'qualibrate_config.core.migration.migrations.v2_v3', 'qualibrate_config.core.migration.migrations.v3_v4', 'qualibrate_config.core.migration.migrations.v4_v5', 'qualibrate_config.core.migration.migrations.v5_v6', 'qualibrate_config.core.migration.utils', 'qualibrate_config.core.project.active', 'qualibrate_config.core.project.common', 'qualibrate_config.core.project.create', 'qualibrate_config.core.project.delete', 'qualibrate_config.core.project.model', 'qualibrate_config.core.project.p_list', 'qualibrate_config.core.project.path', 'qualibrate_config.core.project.rename', 'qualibrate_config.core.project.switch', 'qualibrate_config.core.project.update', 'qualibrate_config.core.qualibrate_version', 'qualibrate_config.core.utils', 'qualibrate_config.file', 'qualibrate_config.models.base.config_base', 'qualibrate_config.models.base.default_value', 'qualibrate_config.models.base.importable', 'qualibrate_config.models.base.path_serializer', 'qualibrate_config.models.calibration_library', 'qualibrate_config.models.composite', 'qualibrate_config.models.db', 'qualibrate_config.models.q_app', 'qualibrate_config.models.qualibrate', 'qualibrate_config.models.remote_services', 'qualibrate_config.models.storage', 'qualibrate_config.models.storage_type', 'qualibrate_config.references.models', 'qualibrate_config.references.resolvers', 'qualibrate_config.resolvers', 'qualibrate_config.validation', 'qualibrate_config.vars']
IMPORT_CHECK = r"(?<![\w.])(?:qualibrate_config)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QUALIBRATE_CONFIG_HELP = [
    "# qualibrate_config - مكتبة qualibrate_config للغة APL",
]

_QUALIBRATE_CONFIG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qualibrate_config_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QUALIBRATE_CONFIG_CONSTS:
        return QUALIBRATE_CONFIG_CONSTS[word]
    if word in QUALIBRATE_CONFIG_FUNCS:
        return QUALIBRATE_CONFIG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QUALIBRATE_CONFIG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QUALIBRATE_CONFIG_TOKEN.sub(_qualibrate_config_replace, text)
