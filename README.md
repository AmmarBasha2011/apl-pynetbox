Last updated: 2026-12-04

# مكتبة pynetbox للغة APL

مكتبة pynetbox للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pynetbox`.

## التثبيت

```
عمار مكتبة تحميل pynetbox
```

أو من داخل مشروعك:

```apl
استورد pynetbox
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pynetbox`، فلازم تكون متسطبة:

```
pip install pynetbox
```

## الكلمات اللي بتضيفها

**122 عنصراً عربياً** (الدوال: 120، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بينيتبوكس_كور_اب_اب` | `pynetbox.core.app.App` | دالة |
| `بينيتبوكس_كور_اب_اب_إعداد` | `pynetbox.core.app.App.config` | دالة |
| `بينيتبوكس_كور_اب_اب_يندبوينت` | `pynetbox.core.app.App.endpoint` | دالة |
| `بينيتبوكس_كور_اب_بلوجينس_اب` | `pynetbox.core.app.PluginsApp` | دالة |
| `بينيتبوكس_كور_اب_بلوجينس_اب_ينستاليد_بلوجينس` | `pynetbox.core.app.PluginsApp.installed_plugins` | دالة |
| `بينيتبوكس_كور_ابي_ابي` | `pynetbox.core.api.Api` | دالة |
| `بينيتبوكس_كور_ابي_ابي_إنشاء_توكين` | `pynetbox.core.api.Api.create_token` | دالة |
| `بينيتبوكس_كور_ابي_ابي_ستاتوس` | `pynetbox.core.api.Api.status` | دالة |
| `بينيتبوكس_كور_ابي_ابي_فعّل_برانتش` | `pynetbox.core.api.Api.activate_branch` | دالة |
| `بينيتبوكس_كور_ابي_ابي_وبينابي` | `pynetbox.core.api.Api.openapi` | دالة |
| `بينيتبوكس_كور_ريسبونس_باثابل_ريكورد` | `pynetbox.core.response.PathableRecord` | دالة |
| `بينيتبوكس_كور_ريسبونس_باثابل_ريكورد_باثس` | `pynetbox.core.response.PathableRecord.paths` | دالة |
| `بينيتبوكس_كور_ريسبونس_جسون_فيلد` | `pynetbox.core.response.JsonField` | دالة |
| `بينيتبوكس_كور_ريسبونس_جلب_ريتورن` | `pynetbox.core.response.get_return` | دالة |
| `بينيتبوكس_كور_ريسبونس_جينيريك_قائمة_وبجيكت` | `pynetbox.core.response.GenericListObject` | دالة |
| `بينيتبوكس_كور_ريسبونس_جينيريك_قائمة_وبجيكت_سيرياليز` | `pynetbox.core.response.GenericListObject.serialize` | دالة |
| `بينيتبوكس_كور_ريسبونس_ريكورد` | `pynetbox.core.response.Record` | دالة |
| `بينيتبوكس_كور_ريسبونس_ريكورد_احذف` | `pynetbox.core.response.Record.delete` | دالة |
| `بينيتبوكس_كور_ريسبونس_ريكورد_حدّث` | `pynetbox.core.response.Record.update` | دالة |
| `بينيتبوكس_كور_ريسبونس_ريكورد_ساف` | `pynetbox.core.response.Record.save` | دالة |
| `بينيتبوكس_كور_ريسبونس_ريكورد_سيرياليز` | `pynetbox.core.response.Record.serialize` | دالة |
| `بينيتبوكس_كور_ريسبونس_ريكورد_ضبط` | `pynetbox.core.response.RecordSet` | دالة |
| `بينيتبوكس_كور_ريسبونس_ريكورد_ضبط_احذف` | `pynetbox.core.response.RecordSet.delete` | دالة |
| `بينيتبوكس_كور_ريسبونس_ريكورد_ضبط_حدّث` | `pynetbox.core.response.RecordSet.update` | دالة |
| `بينيتبوكس_كور_ريسبونس_ريكورد_فول_ديتيلس` | `pynetbox.core.response.Record.full_details` | دالة |
| `بينيتبوكس_كور_ريسبونس_ريكورد_وبداتيس` | `pynetbox.core.response.Record.updates` | دالة |
| `بينيتبوكس_كور_ريسبونس_سطّح_كوستوم` | `pynetbox.core.response.flatten_custom` | دالة |
| `بينيتبوكس_كور_كويري_الوكاتيون_خطأ` | `pynetbox.core.query.AllocationError` | دالة |
| `بينيتبوكس_كور_كويري_باراميتير_فاليداتيون_خطأ` | `pynetbox.core.query.ParameterValidationError` | دالة |
| `بينيتبوكس_كور_كويري_ريكويست` | `pynetbox.core.query.Request` | دالة |
| `بينيتبوكس_كور_كويري_ريكويست_احذف` | `pynetbox.core.query.Request.delete` | دالة |
| `بينيتبوكس_كور_كويري_ريكويست_باتش` | `pynetbox.core.query.Request.patch` | دالة |
| `بينيتبوكس_كور_كويري_ريكويست_بوت` | `pynetbox.core.query.Request.put` | دالة |
| `بينيتبوكس_كور_كويري_ريكويست_بوست` | `pynetbox.core.query.Request.post` | دالة |
| `بينيتبوكس_كور_كويري_ريكويست_جلب` | `pynetbox.core.query.Request.get` | دالة |
| `بينيتبوكس_كور_كويري_ريكويست_جلب_ستاتوس` | `pynetbox.core.query.Request.get_status` | دالة |
| `بينيتبوكس_كور_كويري_ريكويست_جلب_عدد` | `pynetbox.core.query.Request.get_count` | دالة |
| `بينيتبوكس_كور_كويري_ريكويست_جلب_فيرسيون` | `pynetbox.core.query.Request.get_version` | دالة |
| `بينيتبوكس_كور_كويري_ريكويست_جلب_وبينابي` | `pynetbox.core.query.Request.get_openapi` | دالة |
| `بينيتبوكس_كور_كويري_ريكويست_خطأ` | `pynetbox.core.query.RequestError` | دالة |
| `بينيتبوكس_كور_كويري_ريكويست_خيارات` | `pynetbox.core.query.Request.options` | دالة |
| `بينيتبوكس_كور_كويري_ريكويست_كونكورينت_جلب` | `pynetbox.core.query.Request.concurrent_get` | دالة |
| `بينيتبوكس_كور_كويري_ريكويست_نورماليز_ورل` | `pynetbox.core.query.Request.normalize_url` | دالة |
| `بينيتبوكس_كور_كويري_كالك_باجيس` | `pynetbox.core.query.calc_pages` | دالة |
| `بينيتبوكس_كور_كويري_كونتينت_خطأ` | `pynetbox.core.query.ContentError` | دالة |
| `بينيتبوكس_كور_وتيل_هاشابليديكت` | `pynetbox.core.util.Hashabledict` | دالة |
| `بينيتبوكس_كور_يكستينسيون_يكستينسيون` | `pynetbox.core.extension.Extension` | دالة |
| `بينيتبوكس_كور_يندبوينت_RO_ديتيل_يندبوينت` | `pynetbox.core.endpoint.RODetailEndpoint` | دالة |
| `بينيتبوكس_كور_يندبوينت_RO_ديتيل_يندبوينت_إنشاء` | `pynetbox.core.endpoint.RODetailEndpoint.create` | دالة |
| `بينيتبوكس_كور_يندبوينت_RO_مولتي_فورمات_ديتيل_يندبوينت` | `pynetbox.core.endpoint.ROMultiFormatDetailEndpoint` | دالة |
| `بينيتبوكس_كور_يندبوينت_RO_مولتي_فورمات_ديتيل_يندبوينت_قائمة` | `pynetbox.core.endpoint.ROMultiFormatDetailEndpoint.list` | دالة |
| `بينيتبوكس_كور_يندبوينت_ديتيل_يندبوينت` | `pynetbox.core.endpoint.DetailEndpoint` | دالة |
| `بينيتبوكس_كور_يندبوينت_ديتيل_يندبوينت_إنشاء` | `pynetbox.core.endpoint.DetailEndpoint.create` | دالة |
| `بينيتبوكس_كور_يندبوينت_ديتيل_يندبوينت_قائمة` | `pynetbox.core.endpoint.DetailEndpoint.list` | دالة |
| `بينيتبوكس_كور_يندبوينت_يندبوينت` | `pynetbox.core.endpoint.Endpoint` | دالة |
| `بينيتبوكس_كور_يندبوينت_يندبوينت_إنشاء` | `pynetbox.core.endpoint.Endpoint.create` | دالة |
| `بينيتبوكس_كور_يندبوينت_يندبوينت_احذف` | `pynetbox.core.endpoint.Endpoint.delete` | دالة |
| `بينيتبوكس_كور_يندبوينت_يندبوينت_تشويسيس` | `pynetbox.core.endpoint.Endpoint.choices` | دالة |
| `بينيتبوكس_كور_يندبوينت_يندبوينت_جلب` | `pynetbox.core.endpoint.Endpoint.get` | دالة |
| `بينيتبوكس_كور_يندبوينت_يندبوينت_حدّث` | `pynetbox.core.endpoint.Endpoint.update` | دالة |
| `بينيتبوكس_كور_يندبوينت_يندبوينت_صفّي` | `pynetbox.core.endpoint.Endpoint.filter` | دالة |
| `بينيتبوكس_كور_يندبوينت_يندبوينت_عدد` | `pynetbox.core.endpoint.Endpoint.count` | دالة |
| `بينيتبوكس_كور_يندبوينت_يندبوينت_كل` | `pynetbox.core.endpoint.Endpoint.all` | دالة |
| `بينيتبوكس_موديلس_دسيم_R_وس` | `pynetbox.models.dcim.RUs` | دالة |
| `بينيتبوكس_موديلس_دسيم_بوير_اوتليتس` | `pynetbox.models.dcim.PowerOutlets` | دالة |
| `بينيتبوكس_موديلس_دسيم_بوير_بورتس` | `pynetbox.models.dcim.PowerPorts` | دالة |
| `بينيتبوكس_موديلس_دسيم_بوير_فيدس` | `pynetbox.models.dcim.PowerFeeds` | دالة |
| `بينيتبوكس_موديلس_دسيم_تراسيبل_ريكورد` | `pynetbox.models.dcim.TraceableRecord` | دالة |
| `بينيتبوكس_موديلس_دسيم_تراسيبل_ريكورد_تراك` | `pynetbox.models.dcim.TraceableRecord.trace` | دالة |
| `بينيتبوكس_موديلس_دسيم_تيرميناتيون` | `pynetbox.models.dcim.Termination` | دالة |
| `بينيتبوكس_موديلس_دسيم_ديفيسيس` | `pynetbox.models.dcim.Devices` | دالة |
| `بينيتبوكس_موديلس_دسيم_ديفيك_أنواع` | `pynetbox.models.dcim.DeviceTypes` | دالة |
| `بينيتبوكس_موديلس_دسيم_راك_ريسيرفاتيونس` | `pynetbox.models.dcim.RackReservations` | دالة |
| `بينيتبوكس_موديلس_دسيم_راكس` | `pynetbox.models.dcim.Racks` | دالة |
| `بينيتبوكس_موديلس_دسيم_رير_بورتس` | `pynetbox.models.dcim.RearPorts` | دالة |
| `بينيتبوكس_موديلس_دسيم_فرونت_بورتس` | `pynetbox.models.dcim.FrontPorts` | دالة |
| `بينيتبوكس_موديلس_دسيم_فيرتوال_تشاسيس` | `pynetbox.models.dcim.VirtualChassis` | دالة |
| `بينيتبوكس_موديلس_دسيم_كابليس` | `pynetbox.models.dcim.Cables` | دالة |
| `بينيتبوكس_موديلس_دسيم_كونسول_بورتس` | `pynetbox.models.dcim.ConsolePorts` | دالة |
| `بينيتبوكس_موديلس_دسيم_كونسول_سيرفير_بورتس` | `pynetbox.models.dcim.ConsoleServerPorts` | دالة |
| `بينيتبوكس_موديلس_دسيم_ينتيرفاسيس` | `pynetbox.models.dcim.Interfaces` | دالة |
| `بينيتبوكس_موديلس_دسيم_ينتيرفاك_كونيكتيون` | `pynetbox.models.dcim.InterfaceConnection` | دالة |
| `بينيتبوكس_موديلس_دسيم_ينتيرفاك_كونيكتيونس` | `pynetbox.models.dcim.InterfaceConnections` | دالة |
| `بينيتبوكس_موديلس_سيركويتس_بروفيدير_نيتوركس` | `pynetbox.models.circuits.ProviderNetworks` | دالة |
| `بينيتبوكس_موديلس_سيركويتس_سيركويت_تيرميناتيونس` | `pynetbox.models.circuits.CircuitTerminations` | دالة |
| `بينيتبوكس_موديلس_سيركويتس_سيركويتس` | `pynetbox.models.circuits.Circuits` | دالة |
| `بينيتبوكس_موديلس_سيركويتس_فيرتوال_سيركويت_تيرميناتيونس` | `pynetbox.models.circuits.VirtualCircuitTerminations` | دالة |
| `بينيتبوكس_موديلس_سيركويتس_فيرتوال_سيركويتس` | `pynetbox.models.circuits.VirtualCircuits` | دالة |
| `بينيتبوكس_موديلس_فيرتواليزاتيون_فيرتوال_ماتشين_أنواع` | `pynetbox.models.virtualization.VirtualMachineTypes` | دالة |
| `بينيتبوكس_موديلس_فيرتواليزاتيون_فيرتوال_ماتشينيس` | `pynetbox.models.virtualization.VirtualMachines` | دالة |
| `بينيتبوكس_موديلس_كور_بيانات_ساورسيس` | `pynetbox.models.core.DataSources` | دالة |
| `بينيتبوكس_موديلس_كور_جوبس` | `pynetbox.models.core.Jobs` | دالة |
| `بينيتبوكس_موديلس_كور_وبجيكت_تشانجيس` | `pynetbox.models.core.ObjectChanges` | دالة |
| `بينيتبوكس_موديلس_وسيرس_بيرميسيونس` | `pynetbox.models.users.Permissions` | دالة |
| `بينيتبوكس_موديلس_وسيرس_وسيرس` | `pynetbox.models.users.Users` | دالة |
| `بينيتبوكس_موديلس_ويريليس_ويريليس_لانس` | `pynetbox.models.wireless.WirelessLans` | دالة |
| `بينيتبوكس_موديلس_يبام_اجريجاتيس` | `pynetbox.models.ipam.Aggregates` | دالة |
| `بينيتبوكس_موديلس_يبام_اسن_رانجيس` | `pynetbox.models.ipam.AsnRanges` | دالة |
| `بينيتبوكس_موديلس_يبام_بريفيكسيس` | `pynetbox.models.ipam.Prefixes` | دالة |
| `بينيتبوكس_موديلس_يبام_فلان_جراوبس` | `pynetbox.models.ipam.VlanGroups` | دالة |
| `بينيتبوكس_موديلس_يبام_فلانس` | `pynetbox.models.ipam.Vlans` | دالة |
| `بينيتبوكس_موديلس_يبام_يب_ادريسيس` | `pynetbox.models.ipam.IpAddresses` | دالة |
| `بينيتبوكس_موديلس_يبام_يب_رانجيس` | `pynetbox.models.ipam.IpRanges` | دالة |
| `بينيتبوكس_موديلس_يكستراس_إعداد_كونتيكستس` | `pynetbox.models.extras.ConfigContexts` | دالة |
| `بينيتبوكس_يكستينسيونس_برانتشينج_برانتش_يفينتس` | `pynetbox.extensions.branching.BranchEvents` | دالة |
| `بينيتبوكس_يكستينسيونس_برانتشينج_برانتشابل_موديلس` | `pynetbox.extensions.branching.BranchableModels` | دالة |
| `بينيتبوكس_يكستينسيونس_برانتشينج_برانتشيس` | `pynetbox.extensions.branching.Branches` | دالة |
| `بينيتبوكس_يكستينسيونس_برانتشينج_برانتشيس_ارتشيف` | `pynetbox.extensions.branching.Branches.archive` | دالة |
| `بينيتبوكس_يكستينسيونس_برانتشينج_برانتشيس_تزامن` | `pynetbox.extensions.branching.Branches.sync` | دالة |
| `بينيتبوكس_يكستينسيونس_برانتشينج_برانتشيس_ريفيرت` | `pynetbox.extensions.branching.Branches.revert` | دالة |
| `بينيتبوكس_يكستينسيونس_برانتشينج_برانتشيس_ميرج` | `pynetbox.extensions.branching.Branches.merge` | دالة |
| `بينيتبوكس_يكستينسيونس_برانتشينج_برانتشينج_يكستينسيون` | `pynetbox.extensions.branching.BranchingExtension` | دالة |
| `بينيتبوكس_يكستينسيونس_برانتشينج_تشانجيس` | `pynetbox.extensions.branching.Changes` | دالة |
| `بينيتبوكس_يكستينسيونس_كوستوم_وبجيكتس_ستشيما_ابلي` | `pynetbox.extensions.custom_objects.schema_apply` | دالة |
| `بينيتبوكس_يكستينسيونس_كوستوم_وبجيكتس_ستشيما_بريفيو` | `pynetbox.extensions.custom_objects.schema_preview` | دالة |
| `بينيتبوكس_يكستينسيونس_كوستوم_وبجيكتس_كوستوم_وبجيكت` | `pynetbox.extensions.custom_objects.CustomObject` | دالة |
| `بينيتبوكس_يكستينسيونس_كوستوم_وبجيكتس_كوستوم_وبجيكت_أنواع` | `pynetbox.extensions.custom_objects.CustomObjectTypes` | دالة |
| `بينيتبوكس_يكستينسيونس_كوستوم_وبجيكتس_كوستوم_وبجيكت_نوع_فيلدس` | `pynetbox.extensions.custom_objects.CustomObjectTypeFields` | دالة |
| `بينيتبوكس_يكستينسيونس_كوستوم_وبجيكتس_كوستوم_وبجيكتس_يكستينسيون` | `pynetbox.extensions.custom_objects.CustomObjectsExtension` | دالة |
| `بينيتبوكس_يكستينسيونس_كوستوم_وبجيكتس_لينكيد_وبجيكتس` | `pynetbox.extensions.custom_objects.LinkedObjects` | دالة |
| `بينيتبوكس_كور_ابي_TOKEN_بريفيكس` | `pynetbox.core.api.TOKEN_PREFIX` | ثابت |
| `بينيتبوكس_كور_كويري_TOKEN_بريفيكس` | `pynetbox.core.query.TOKEN_PREFIX` | ثابت |
