"""مولّد تلقائياً — مكتبة osmium لـ APL.

مكتبة osmium للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية osmium، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSMIUM_FUNCS = {
    "وسميوم_اري_اري_ماناجير": "osmium.area.AreaManager",
    "وسميوم_اري_اري_ماناجير_أول_باس_هاندلير": "osmium.area.AreaManager.first_pass_handler",
    "وسميوم_اري_اري_ماناجير_بوفير_هاندلير": "osmium.area.AreaManagerBufferHandler",
    "وسميوم_اري_اري_ماناجير_ثانية_باس_إلى_بوفير": "osmium.area.AreaManager.second_pass_to_buffer",
    "وسميوم_اري_اري_ماناجير_ثانية_باس_هاندلير": "osmium.area.AreaManager.second_pass_handler",
    "وسميوم_اري_اري_ماناجير_ثانية_باس_هاندلير_2": "osmium.area.AreaManagerSecondPassHandler",
    "وسميوم_باك_ريفيرينك_وريتير_باك_ريفيرينك_وريتير": "osmium.back_reference_writer.BackReferenceWriter",
    "وسميوم_باك_ريفيرينك_وريتير_باك_ريفيرينك_وريتير_أضف": "osmium.back_reference_writer.BackReferenceWriter.add",
    "وسميوم_باك_ريفيرينك_وريتير_باك_ريفيرينك_وريتير_أضف_ريلاتيون": "osmium.back_reference_writer.BackReferenceWriter.add_relation",
    "وسميوم_باك_ريفيرينك_وريتير_باك_ريفيرينك_وريتير_أضف_نود": "osmium.back_reference_writer.BackReferenceWriter.add_node",
    "وسميوم_باك_ريفيرينك_وريتير_باك_ريفيرينك_وريتير_أضف_وي": "osmium.back_reference_writer.BackReferenceWriter.add_way",
    "وسميوم_باك_ريفيرينك_وريتير_باك_ريفيرينك_وريتير_أغلق": "osmium.back_reference_writer.BackReferenceWriter.close",
    "وسميوم_تولس_بيوسميوم_جلب_تشانجيس_اكتب_نهاية_تسلسل": "osmium.tools.pyosmium_get_changes.write_end_sequence",
    "وسميوم_تولس_بيوسميوم_جلب_تشانجيس_بيوسميوم_جلب_تشانجيس": "osmium.tools.pyosmium_get_changes.pyosmium_get_changes",
    "وسميوم_تولس_بيوسميوم_جلب_تشانجيس_جلب_ارج_بارسير": "osmium.tools.pyosmium_get_changes.get_arg_parser",
    "وسميوم_تولس_بيوسميوم_جلب_تشانجيس_مين": "osmium.tools.pyosmium_get_changes.main",
    "وسميوم_تولس_بيوسميوم_وب_إلى_تاريخ_بيوسميوم_وب_إلى_تاريخ": "osmium.tools.pyosmium_up_to_date.pyosmium_up_to_date",
    "وسميوم_تولس_بيوسميوم_وب_إلى_تاريخ_جلب_ارج_بارسير": "osmium.tools.pyosmium_up_to_date.get_arg_parser",
    "وسميوم_تولس_بيوسميوم_وب_إلى_تاريخ_حدّث_فروم_كوستوم_سيرفير": "osmium.tools.pyosmium_up_to_date.update_from_custom_server",
    "وسميوم_تولس_بيوسميوم_وب_إلى_تاريخ_حدّث_فروم_وسم_سيرفير": "osmium.tools.pyosmium_up_to_date.update_from_osm_server",
    "وسميوم_تولس_بيوسميوم_وب_إلى_تاريخ_كومبوت_بدء_بوينت": "osmium.tools.pyosmium_up_to_date.compute_start_point",
    "وسميوم_تولس_بيوسميوم_وب_إلى_تاريخ_مين": "osmium.tools.pyosmium_up_to_date.main",
    "وسميوم_تولس_كومون_ريبليكاتيون_بدء": "osmium.tools.common.ReplicationStart",
    "وسميوم_تولس_كومون_ريبليكاتيون_بدء_جلب_تسلسل": "osmium.tools.common.ReplicationStart.get_sequence",
    "وسميوم_تولس_كومون_ريبليكاتيون_بدء_جلب_نهاية_تسلسل": "osmium.tools.common.ReplicationStart.get_end_sequence",
    "وسميوم_تولس_كومون_ريبليكاتيون_بدء_فروم_تاريخ": "osmium.tools.common.ReplicationStart.from_date",
    "وسميوم_تولس_كومون_ريبليكاتيون_بدء_فروم_وسم_ملف": "osmium.tools.common.ReplicationStart.from_osm_file",
    "وسميوم_تولس_كومون_ريبليكاتيون_بدء_فروم_يد": "osmium.tools.common.ReplicationStart.from_id",
    "وسميوم_جيوم_WKB_فاكتوري": "osmium.geom.WKBFactory",
    "وسميوم_جيوم_WKB_فاكتوري_إنشاء_بوينت": "osmium.geom.WKBFactory.create_point",
    "وسميوم_جيوم_WKB_فاكتوري_إنشاء_لينيسترينج": "osmium.geom.WKBFactory.create_linestring",
    "وسميوم_جيوم_WKB_فاكتوري_إنشاء_مولتيبوليجون": "osmium.geom.WKBFactory.create_multipolygon",
    "وسميوم_جيوم_WKT_فاكتوري": "osmium.geom.WKTFactory",
    "وسميوم_جيوم_WKT_فاكتوري_إنشاء_بوينت": "osmium.geom.WKTFactory.create_point",
    "وسميوم_جيوم_WKT_فاكتوري_إنشاء_لينيسترينج": "osmium.geom.WKTFactory.create_linestring",
    "وسميوم_جيوم_WKT_فاكتوري_إنشاء_مولتيبوليجون": "osmium.geom.WKTFactory.create_multipolygon",
    "وسميوم_جيوم_جيو_JSON_فاكتوري": "osmium.geom.GeoJSONFactory",
    "وسميوم_جيوم_جيو_JSON_فاكتوري_إنشاء_بوينت": "osmium.geom.GeoJSONFactory.create_point",
    "وسميوم_جيوم_جيو_JSON_فاكتوري_إنشاء_لينيسترينج": "osmium.geom.GeoJSONFactory.create_linestring",
    "وسميوم_جيوم_جيو_JSON_فاكتوري_إنشاء_مولتيبوليجون": "osmium.geom.GeoJSONFactory.create_multipolygon",
    "وسميوم_جيوم_ديريكتيون": "osmium.geom.direction",
    "وسميوم_جيوم_كورديناتيس": "osmium.geom.Coordinates",
    "وسميوم_جيوم_كورديناتيس_فاليد": "osmium.geom.Coordinates.valid",
    "وسميوم_جيوم_وس_نوديس": "osmium.geom.use_nodes",
    "وسميوم_ريبليكاتيون_سيرفير_دونلود_نتيجة": "osmium.replication.server.DownloadResult",
    "وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير": "osmium.replication.server.ReplicationServer",
    "وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_أغلق": "osmium.replication.server.ReplicationServer.close",
    "وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_ابلي_ديفس": "osmium.replication.server.ReplicationServer.apply_diffs",
    "وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_ابلي_ديفس_إلى_ملف": "osmium.replication.server.ReplicationServer.apply_diffs_to_file",
    "وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_افتح_ورل": "osmium.replication.server.ReplicationServer.open_url",
    "وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_تيميستامب_إلى_تسلسل": "osmium.replication.server.ReplicationServer.timestamp_to_sequence",
    "وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_جلب_حالة_معلومات": "osmium.replication.server.ReplicationServer.get_state_info",
    "وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_جلب_حالة_ورل": "osmium.replication.server.ReplicationServer.get_state_url",
    "وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_جلب_ديف_بلوك": "osmium.replication.server.ReplicationServer.get_diff_block",
    "وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_جلب_ديف_ورل": "osmium.replication.server.ReplicationServer.get_diff_url",
    "وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_ضبط_ريكويست_باراميتير": "osmium.replication.server.ReplicationServer.set_request_parameter",
    "وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_كوليكت_ديفس": "osmium.replication.server.ReplicationServer.collect_diffs",
    "وسميوم_ريبليكاتيون_سيرفير_ريبليكاتيون_سيرفير_ماك_ريكويست": "osmium.replication.server.ReplicationServer.make_request",
    "وسميوم_ريبليكاتيون_سيرفير_وسموسيس_حالة": "osmium.replication.server.OsmosisState",
    "وسميوم_ريبليكاتيون_وتيلس_جلب_ريبليكاتيون_هيدير": "osmium.replication.utils.get_replication_header",
    "وسميوم_ريبليكاتيون_وتيلس_ريبليكاتيون_هيدير": "osmium.replication.utils.ReplicationHeader",
    "وسميوم_سيمبل_هاندلير_سيمبل_هاندلير": "osmium.simple_handler.SimpleHandler",
    "وسميوم_سيمبل_هاندلير_سيمبل_هاندلير_ابلي_بوفير": "osmium.simple_handler.SimpleHandler.apply_buffer",
    "وسميوم_سيمبل_هاندلير_سيمبل_هاندلير_ابلي_ملف": "osmium.simple_handler.SimpleHandler.apply_file",
    "وسميوم_سيمبل_هاندلير_سيمبل_هاندلير_ينابليد_فور": "osmium.simple_handler.SimpleHandler.enabled_for",
    "وسميوم_صفّي_تاج_صفّي": "osmium.filter.TagFilter",
    "وسميوم_صفّي_جيو_ينتيرفاك_صفّي": "osmium.filter.GeoInterfaceFilter",
    "وسميوم_صفّي_مفتاح_صفّي": "osmium.filter.KeyFilter",
    "وسميوم_صفّي_يد_صفّي": "osmium.filter.IdFilter",
    "وسميوم_صفّي_يمبتي_تاج_صفّي": "osmium.filter.EmptyTagFilter",
    "وسميوم_صفّي_ينتيتي_صفّي": "osmium.filter.EntityFilter",
    "وسميوم_فهرس_لوكاتيون_تابل": "osmium.index.LocationTable",
    "وسميوم_فهرس_لوكاتيون_تابل_امسح": "osmium.index.LocationTable.clear",
    "وسميوم_فهرس_لوكاتيون_تابل_جلب": "osmium.index.LocationTable.get",
    "وسميوم_فهرس_لوكاتيون_تابل_ضبط": "osmium.index.LocationTable.set",
    "وسميوم_فهرس_لوكاتيون_تابل_وسيد_ميموري": "osmium.index.LocationTable.used_memory",
    "وسميوم_فهرس_يد_ضبط": "osmium.index.IdSet",
    "وسميوم_فهرس_يد_ضبط_امسح": "osmium.index.IdSet.clear",
    "وسميوم_فهرس_يد_ضبط_جلب": "osmium.index.IdSet.get",
    "وسميوم_فهرس_يد_ضبط_ضبط": "osmium.index.IdSet.set",
    "وسميوم_فهرس_يد_ضبط_ونسيت": "osmium.index.IdSet.unset",
    "وسميوم_فهرس_يد_ضبط_يمبتي": "osmium.index.IdSet.empty",
    "وسميوم_فوروارد_ريفيرينك_وريتير_فوروارد_ريفيرينك_وريتير": "osmium.forward_reference_writer.ForwardReferenceWriter",
    "وسميوم_فوروارد_ريفيرينك_وريتير_فوروارد_ريفيرينك_وريتير_أضف": "osmium.forward_reference_writer.ForwardReferenceWriter.add",
    "وسميوم_فوروارد_ريفيرينك_وريتير_فوروارد_ريفيرينك_وريتير_أضف_ريلاتيون": "osmium.forward_reference_writer.ForwardReferenceWriter.add_relation",
    "وسميوم_فوروارد_ريفيرينك_وريتير_فوروارد_ريفيرينك_وريتير_أضف_نود": "osmium.forward_reference_writer.ForwardReferenceWriter.add_node",
    "وسميوم_فوروارد_ريفيرينك_وريتير_فوروارد_ريفيرينك_وريتير_أضف_وي": "osmium.forward_reference_writer.ForwardReferenceWriter.add_way",
    "وسميوم_فوروارد_ريفيرينك_وريتير_فوروارد_ريفيرينك_وريتير_أغلق": "osmium.forward_reference_writer.ForwardReferenceWriter.close",
    "وسميوم_ملف_بروسيسور_اضمم_بروسيسورس": "osmium.file_processor.zip_processors",
    "وسميوم_ملف_بروسيسور_ملف_بروسيسور": "osmium.file_processor.FileProcessor",
    "وسميوم_ملف_بروسيسور_ملف_بروسيسور_هاندلير_فور_فيلتيريد": "osmium.file_processor.FileProcessor.handler_for_filtered",
    "وسميوم_ملف_بروسيسور_ملف_بروسيسور_ويث_اريس": "osmium.file_processor.FileProcessor.with_areas",
    "وسميوم_ملف_بروسيسور_ملف_بروسيسور_ويث_صفّي": "osmium.file_processor.FileProcessor.with_filter",
    "وسميوم_ملف_بروسيسور_ملف_بروسيسور_ويث_لوكاتيونس": "osmium.file_processor.FileProcessor.with_locations",
    "وسميوم_هيلبير_اكتب_هاندلير": "osmium.helper.WriteHandler",
    "وسميوم_هيلبير_ماك_سيمبل_هاندلير": "osmium.helper.make_simple_handler",
    "وسميوم_وسم_أنواع_OSM_وبجيكت": "osmium.osm.types.OSMObject",
    "وسميوم_وسم_أنواع_OSM_وبجيكت_بوسيتيف_يد": "osmium.osm.types.OSMObject.positive_id",
    "وسميوم_وسم_أنواع_OSM_وبجيكت_نوع_نص": "osmium.osm.types.OSMObject.type_str",
    "وسميوم_وسم_أنواع_OSM_وبجيكت_هل_اري": "osmium.osm.types.OSMObject.is_area",
    "وسميوم_وسم_أنواع_OSM_وبجيكت_هل_ريلاتيون": "osmium.osm.types.OSMObject.is_relation",
    "وسميوم_وسم_أنواع_OSM_وبجيكت_هل_نود": "osmium.osm.types.OSMObject.is_node",
    "وسميوم_وسم_أنواع_OSM_وبجيكت_هل_وي": "osmium.osm.types.OSMObject.is_way",
    "وسميوم_وسم_أنواع_OSM_وبجيكت_وسير_هل_انونيماوس": "osmium.osm.types.OSMObject.user_is_anonymous",
    "وسميوم_وسم_أنواع_اري": "osmium.osm.types.Area",
    "وسميوم_وسم_أنواع_اري_اوتير_رينجس": "osmium.osm.types.Area.outer_rings",
    "وسميوم_وسم_أنواع_اري_فروم_وي": "osmium.osm.types.Area.from_way",
    "وسميوم_وسم_أنواع_اري_نوع_نص": "osmium.osm.types.Area.type_str",
    "وسميوم_وسم_أنواع_اري_نوم_رينجس": "osmium.osm.types.Area.num_rings",
    "وسميوم_وسم_أنواع_اري_هل_مولتيبوليجون": "osmium.osm.types.Area.is_multipolygon",
    "وسميوم_وسم_أنواع_اري_وريج_يد": "osmium.osm.types.Area.orig_id",
    "وسميوم_وسم_أنواع_اري_ينير_رينجس": "osmium.osm.types.Area.inner_rings",
    "وسميوم_وسم_أنواع_اوتير_رينج": "osmium.osm.types.OuterRing",
    "وسميوم_وسم_أنواع_اوتير_رينج_مكرر": "osmium.osm.types.OuterRingIterator",
    "وسميوم_وسم_أنواع_تاج": "osmium.osm.types.Tag",
    "وسميوم_وسم_أنواع_تاج_قائمة": "osmium.osm.types.TagList",
    "وسميوم_وسم_أنواع_تاج_قائمة_جلب": "osmium.osm.types.TagList.get",
    "وسميوم_وسم_أنواع_تاج_مكرر": "osmium.osm.types.TagIterator",
    "وسميوم_وسم_أنواع_تشانجيسيت": "osmium.osm.types.Changeset",
    "وسميوم_وسم_أنواع_تشانجيسيت_نوع_نص": "osmium.osm.types.Changeset.type_str",
    "وسميوم_وسم_أنواع_تشانجيسيت_وسير_هل_انونيماوس": "osmium.osm.types.Changeset.user_is_anonymous",
    "وسميوم_وسم_أنواع_ريلاتيون": "osmium.osm.types.Relation",
    "وسميوم_وسم_أنواع_ريلاتيون_ريبلاك": "osmium.osm.types.Relation.replace",
    "وسميوم_وسم_أنواع_ريلاتيون_ميمبير": "osmium.osm.types.RelationMember",
    "وسميوم_وسم_أنواع_ريلاتيون_ميمبير_قائمة": "osmium.osm.types.RelationMemberList",
    "وسميوم_وسم_أنواع_ريلاتيون_نوع_نص": "osmium.osm.types.Relation.type_str",
    "وسميوم_وسم_أنواع_ميمبير_مكرر": "osmium.osm.types.MemberIterator",
    "وسميوم_وسم_أنواع_نود": "osmium.osm.types.Node",
    "وسميوم_وسم_أنواع_نود_ريبلاك": "osmium.osm.types.Node.replace",
    "وسميوم_وسم_أنواع_نود_ريف": "osmium.osm.types.NodeRef",
    "وسميوم_وسم_أنواع_نود_ريف_قائمة": "osmium.osm.types.NodeRefList",
    "وسميوم_وسم_أنواع_نود_ريف_قائمة_نهاية_هاف_سام_لوكاتيون": "osmium.osm.types.NodeRefList.ends_have_same_location",
    "وسميوم_وسم_أنواع_نود_ريف_قائمة_نهاية_هاف_سام_يد": "osmium.osm.types.NodeRefList.ends_have_same_id",
    "وسميوم_وسم_أنواع_نود_ريف_قائمة_هل_كلوسيد": "osmium.osm.types.NodeRefList.is_closed",
    "وسميوم_وسم_أنواع_نود_نوع_نص": "osmium.osm.types.Node.type_str",
    "وسميوم_وسم_أنواع_وي": "osmium.osm.types.Way",
    "وسميوم_وسم_أنواع_وي_ريبلاك": "osmium.osm.types.Way.replace",
    "وسميوم_وسم_أنواع_وي_نهاية_هاف_سام_لوكاتيون": "osmium.osm.types.Way.ends_have_same_location",
    "وسميوم_وسم_أنواع_وي_نهاية_هاف_سام_يد": "osmium.osm.types.Way.ends_have_same_id",
    "وسميوم_وسم_أنواع_وي_نود_قائمة": "osmium.osm.types.WayNodeList",
    "وسميوم_وسم_أنواع_وي_نوع_نص": "osmium.osm.types.Way.type_str",
    "وسميوم_وسم_أنواع_وي_هل_كلوسيد": "osmium.osm.types.Way.is_closed",
    "وسميوم_وسم_أنواع_ينير_رينج": "osmium.osm.types.InnerRing",
    "وسميوم_وسم_أنواع_ينير_رينج_مكرر": "osmium.osm.types.InnerRingIterator",
    "وسميوم_وسم_موتابل_OSM_وبجيكت": "osmium.osm.mutable.OSMObject",
    "وسميوم_وسم_موتابل_إنشاء_موتابل_ريلاتيون": "osmium.osm.mutable.create_mutable_relation",
    "وسميوم_وسم_موتابل_إنشاء_موتابل_نود": "osmium.osm.mutable.create_mutable_node",
    "وسميوم_وسم_موتابل_إنشاء_موتابل_وي": "osmium.osm.mutable.create_mutable_way",
    "وسميوم_وسم_موتابل_ريلاتيون": "osmium.osm.mutable.Relation",
    "وسميوم_وسم_موتابل_نود": "osmium.osm.mutable.Node",
    "وسميوم_وسم_موتابل_وي": "osmium.osm.mutable.Way",
    "وسميوم_يو_ثريد_بول": "osmium.io.ThreadPool",
    "وسميوم_يو_ثريد_بول_كويوي_حجم": "osmium.io.ThreadPool.queue_size",
    "وسميوم_يو_ثريد_بول_كويوي_يمبتي": "osmium.io.ThreadPool.queue_empty",
    "وسميوم_يو_ريدير": "osmium.io.Reader",
    "وسميوم_يو_ريدير_أغلق": "osmium.io.Reader.close",
    "وسميوم_يو_ريدير_هيدير": "osmium.io.Reader.header",
    "وسميوم_يو_ريدير_يوف": "osmium.io.Reader.eof",
    "وسميوم_يو_ملف": "osmium.io.File",
    "وسميوم_يو_ملف_بارس_فورمات": "osmium.io.File.parse_format",
    "وسميوم_يو_ملف_بوفير": "osmium.io.FileBuffer",
    "وسميوم_يو_ملف_بوفير_بارس_فورمات": "osmium.io.FileBuffer.parse_format",
    "وسميوم_يو_هيدير": "osmium.io.Header",
    "وسميوم_يو_هيدير_أضف_بوكس": "osmium.io.Header.add_box",
    "وسميوم_يو_هيدير_بوكس": "osmium.io.Header.box",
    "وسميوم_يو_هيدير_جلب": "osmium.io.Header.get",
    "وسميوم_يو_هيدير_ضبط": "osmium.io.Header.set",
    "وسميوم_يو_وريتير": "osmium.io.Writer",
    "وسميوم_يو_وريتير_أغلق": "osmium.io.Writer.close",
}

OSMIUM_CONSTS = {
    "وسميوم_سيمبل_هاندلير_TYPE_تشيكينج": "osmium.simple_handler.TYPE_CHECKING",
    "وسميوم_هيلبير_TYPE_تشيكينج": "osmium.helper.TYPE_CHECKING",
    "وسميوم_وسم_أنواع_TYPE_تشيكينج": "osmium.osm.types.TYPE_CHECKING",
    "وسميوم_وسم_موتابل_TYPE_تشيكينج": "osmium.osm.mutable.TYPE_CHECKING",
}

IMPORT_MODULES = ['osmium', 'osmium.area', 'osmium.back_reference_writer', 'osmium.file_processor', 'osmium.filter', 'osmium.forward_reference_writer', 'osmium.geom', 'osmium.helper', 'osmium.index', 'osmium.io', 'osmium.osm.mutable', 'osmium.osm.types', 'osmium.replication.server', 'osmium.replication.utils', 'osmium.simple_handler', 'osmium.tools.common', 'osmium.tools.pyosmium_get_changes', 'osmium.tools.pyosmium_up_to_date']
IMPORT_CHECK = r"(?<![\w.])(?:osmium)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSMIUM_HELP = [
    "# osmium - مكتبة osmium للغة APL",
]

_OSMIUM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _osmium_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSMIUM_CONSTS:
        return OSMIUM_CONSTS[word]
    if word in OSMIUM_FUNCS:
        return OSMIUM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSMIUM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSMIUM_TOKEN.sub(_osmium_replace, text)
