"""مولّد تلقائياً — مكتبة pynetbox لـ APL.

مكتبة pynetbox للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pynetbox، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYNETBOX_FUNCS = {
    "بينيتبوكس_كور_اب_اب": "pynetbox.core.app.App",
    "بينيتبوكس_كور_اب_اب_إعداد": "pynetbox.core.app.App.config",
    "بينيتبوكس_كور_اب_اب_يندبوينت": "pynetbox.core.app.App.endpoint",
    "بينيتبوكس_كور_اب_بلوجينس_اب": "pynetbox.core.app.PluginsApp",
    "بينيتبوكس_كور_اب_بلوجينس_اب_ينستاليد_بلوجينس": "pynetbox.core.app.PluginsApp.installed_plugins",
    "بينيتبوكس_كور_ابي_ابي": "pynetbox.core.api.Api",
    "بينيتبوكس_كور_ابي_ابي_إنشاء_توكين": "pynetbox.core.api.Api.create_token",
    "بينيتبوكس_كور_ابي_ابي_ستاتوس": "pynetbox.core.api.Api.status",
    "بينيتبوكس_كور_ابي_ابي_فعّل_برانتش": "pynetbox.core.api.Api.activate_branch",
    "بينيتبوكس_كور_ابي_ابي_وبينابي": "pynetbox.core.api.Api.openapi",
    "بينيتبوكس_كور_ريسبونس_باثابل_ريكورد": "pynetbox.core.response.PathableRecord",
    "بينيتبوكس_كور_ريسبونس_باثابل_ريكورد_باثس": "pynetbox.core.response.PathableRecord.paths",
    "بينيتبوكس_كور_ريسبونس_جسون_فيلد": "pynetbox.core.response.JsonField",
    "بينيتبوكس_كور_ريسبونس_جلب_ريتورن": "pynetbox.core.response.get_return",
    "بينيتبوكس_كور_ريسبونس_جينيريك_قائمة_وبجيكت": "pynetbox.core.response.GenericListObject",
    "بينيتبوكس_كور_ريسبونس_جينيريك_قائمة_وبجيكت_سيرياليز": "pynetbox.core.response.GenericListObject.serialize",
    "بينيتبوكس_كور_ريسبونس_ريكورد": "pynetbox.core.response.Record",
    "بينيتبوكس_كور_ريسبونس_ريكورد_احذف": "pynetbox.core.response.Record.delete",
    "بينيتبوكس_كور_ريسبونس_ريكورد_حدّث": "pynetbox.core.response.Record.update",
    "بينيتبوكس_كور_ريسبونس_ريكورد_ساف": "pynetbox.core.response.Record.save",
    "بينيتبوكس_كور_ريسبونس_ريكورد_سيرياليز": "pynetbox.core.response.Record.serialize",
    "بينيتبوكس_كور_ريسبونس_ريكورد_ضبط": "pynetbox.core.response.RecordSet",
    "بينيتبوكس_كور_ريسبونس_ريكورد_ضبط_احذف": "pynetbox.core.response.RecordSet.delete",
    "بينيتبوكس_كور_ريسبونس_ريكورد_ضبط_حدّث": "pynetbox.core.response.RecordSet.update",
    "بينيتبوكس_كور_ريسبونس_ريكورد_فول_ديتيلس": "pynetbox.core.response.Record.full_details",
    "بينيتبوكس_كور_ريسبونس_ريكورد_وبداتيس": "pynetbox.core.response.Record.updates",
    "بينيتبوكس_كور_ريسبونس_سطّح_كوستوم": "pynetbox.core.response.flatten_custom",
    "بينيتبوكس_كور_كويري_الوكاتيون_خطأ": "pynetbox.core.query.AllocationError",
    "بينيتبوكس_كور_كويري_باراميتير_فاليداتيون_خطأ": "pynetbox.core.query.ParameterValidationError",
    "بينيتبوكس_كور_كويري_ريكويست": "pynetbox.core.query.Request",
    "بينيتبوكس_كور_كويري_ريكويست_احذف": "pynetbox.core.query.Request.delete",
    "بينيتبوكس_كور_كويري_ريكويست_باتش": "pynetbox.core.query.Request.patch",
    "بينيتبوكس_كور_كويري_ريكويست_بوت": "pynetbox.core.query.Request.put",
    "بينيتبوكس_كور_كويري_ريكويست_بوست": "pynetbox.core.query.Request.post",
    "بينيتبوكس_كور_كويري_ريكويست_جلب": "pynetbox.core.query.Request.get",
    "بينيتبوكس_كور_كويري_ريكويست_جلب_ستاتوس": "pynetbox.core.query.Request.get_status",
    "بينيتبوكس_كور_كويري_ريكويست_جلب_عدد": "pynetbox.core.query.Request.get_count",
    "بينيتبوكس_كور_كويري_ريكويست_جلب_فيرسيون": "pynetbox.core.query.Request.get_version",
    "بينيتبوكس_كور_كويري_ريكويست_جلب_وبينابي": "pynetbox.core.query.Request.get_openapi",
    "بينيتبوكس_كور_كويري_ريكويست_خطأ": "pynetbox.core.query.RequestError",
    "بينيتبوكس_كور_كويري_ريكويست_خيارات": "pynetbox.core.query.Request.options",
    "بينيتبوكس_كور_كويري_ريكويست_كونكورينت_جلب": "pynetbox.core.query.Request.concurrent_get",
    "بينيتبوكس_كور_كويري_ريكويست_نورماليز_ورل": "pynetbox.core.query.Request.normalize_url",
    "بينيتبوكس_كور_كويري_كالك_باجيس": "pynetbox.core.query.calc_pages",
    "بينيتبوكس_كور_كويري_كونتينت_خطأ": "pynetbox.core.query.ContentError",
    "بينيتبوكس_كور_وتيل_هاشابليديكت": "pynetbox.core.util.Hashabledict",
    "بينيتبوكس_كور_يكستينسيون_يكستينسيون": "pynetbox.core.extension.Extension",
    "بينيتبوكس_كور_يندبوينت_RO_ديتيل_يندبوينت": "pynetbox.core.endpoint.RODetailEndpoint",
    "بينيتبوكس_كور_يندبوينت_RO_ديتيل_يندبوينت_إنشاء": "pynetbox.core.endpoint.RODetailEndpoint.create",
    "بينيتبوكس_كور_يندبوينت_RO_مولتي_فورمات_ديتيل_يندبوينت": "pynetbox.core.endpoint.ROMultiFormatDetailEndpoint",
    "بينيتبوكس_كور_يندبوينت_RO_مولتي_فورمات_ديتيل_يندبوينت_قائمة": "pynetbox.core.endpoint.ROMultiFormatDetailEndpoint.list",
    "بينيتبوكس_كور_يندبوينت_ديتيل_يندبوينت": "pynetbox.core.endpoint.DetailEndpoint",
    "بينيتبوكس_كور_يندبوينت_ديتيل_يندبوينت_إنشاء": "pynetbox.core.endpoint.DetailEndpoint.create",
    "بينيتبوكس_كور_يندبوينت_ديتيل_يندبوينت_قائمة": "pynetbox.core.endpoint.DetailEndpoint.list",
    "بينيتبوكس_كور_يندبوينت_يندبوينت": "pynetbox.core.endpoint.Endpoint",
    "بينيتبوكس_كور_يندبوينت_يندبوينت_إنشاء": "pynetbox.core.endpoint.Endpoint.create",
    "بينيتبوكس_كور_يندبوينت_يندبوينت_احذف": "pynetbox.core.endpoint.Endpoint.delete",
    "بينيتبوكس_كور_يندبوينت_يندبوينت_تشويسيس": "pynetbox.core.endpoint.Endpoint.choices",
    "بينيتبوكس_كور_يندبوينت_يندبوينت_جلب": "pynetbox.core.endpoint.Endpoint.get",
    "بينيتبوكس_كور_يندبوينت_يندبوينت_حدّث": "pynetbox.core.endpoint.Endpoint.update",
    "بينيتبوكس_كور_يندبوينت_يندبوينت_صفّي": "pynetbox.core.endpoint.Endpoint.filter",
    "بينيتبوكس_كور_يندبوينت_يندبوينت_عدد": "pynetbox.core.endpoint.Endpoint.count",
    "بينيتبوكس_كور_يندبوينت_يندبوينت_كل": "pynetbox.core.endpoint.Endpoint.all",
    "بينيتبوكس_موديلس_دسيم_R_وس": "pynetbox.models.dcim.RUs",
    "بينيتبوكس_موديلس_دسيم_بوير_اوتليتس": "pynetbox.models.dcim.PowerOutlets",
    "بينيتبوكس_موديلس_دسيم_بوير_بورتس": "pynetbox.models.dcim.PowerPorts",
    "بينيتبوكس_موديلس_دسيم_بوير_فيدس": "pynetbox.models.dcim.PowerFeeds",
    "بينيتبوكس_موديلس_دسيم_تراسيبل_ريكورد": "pynetbox.models.dcim.TraceableRecord",
    "بينيتبوكس_موديلس_دسيم_تراسيبل_ريكورد_تراك": "pynetbox.models.dcim.TraceableRecord.trace",
    "بينيتبوكس_موديلس_دسيم_تيرميناتيون": "pynetbox.models.dcim.Termination",
    "بينيتبوكس_موديلس_دسيم_ديفيسيس": "pynetbox.models.dcim.Devices",
    "بينيتبوكس_موديلس_دسيم_ديفيك_أنواع": "pynetbox.models.dcim.DeviceTypes",
    "بينيتبوكس_موديلس_دسيم_راك_ريسيرفاتيونس": "pynetbox.models.dcim.RackReservations",
    "بينيتبوكس_موديلس_دسيم_راكس": "pynetbox.models.dcim.Racks",
    "بينيتبوكس_موديلس_دسيم_رير_بورتس": "pynetbox.models.dcim.RearPorts",
    "بينيتبوكس_موديلس_دسيم_فرونت_بورتس": "pynetbox.models.dcim.FrontPorts",
    "بينيتبوكس_موديلس_دسيم_فيرتوال_تشاسيس": "pynetbox.models.dcim.VirtualChassis",
    "بينيتبوكس_موديلس_دسيم_كابليس": "pynetbox.models.dcim.Cables",
    "بينيتبوكس_موديلس_دسيم_كونسول_بورتس": "pynetbox.models.dcim.ConsolePorts",
    "بينيتبوكس_موديلس_دسيم_كونسول_سيرفير_بورتس": "pynetbox.models.dcim.ConsoleServerPorts",
    "بينيتبوكس_موديلس_دسيم_ينتيرفاسيس": "pynetbox.models.dcim.Interfaces",
    "بينيتبوكس_موديلس_دسيم_ينتيرفاك_كونيكتيون": "pynetbox.models.dcim.InterfaceConnection",
    "بينيتبوكس_موديلس_دسيم_ينتيرفاك_كونيكتيونس": "pynetbox.models.dcim.InterfaceConnections",
    "بينيتبوكس_موديلس_سيركويتس_بروفيدير_نيتوركس": "pynetbox.models.circuits.ProviderNetworks",
    "بينيتبوكس_موديلس_سيركويتس_سيركويت_تيرميناتيونس": "pynetbox.models.circuits.CircuitTerminations",
    "بينيتبوكس_موديلس_سيركويتس_سيركويتس": "pynetbox.models.circuits.Circuits",
    "بينيتبوكس_موديلس_سيركويتس_فيرتوال_سيركويت_تيرميناتيونس": "pynetbox.models.circuits.VirtualCircuitTerminations",
    "بينيتبوكس_موديلس_سيركويتس_فيرتوال_سيركويتس": "pynetbox.models.circuits.VirtualCircuits",
    "بينيتبوكس_موديلس_فيرتواليزاتيون_فيرتوال_ماتشين_أنواع": "pynetbox.models.virtualization.VirtualMachineTypes",
    "بينيتبوكس_موديلس_فيرتواليزاتيون_فيرتوال_ماتشينيس": "pynetbox.models.virtualization.VirtualMachines",
    "بينيتبوكس_موديلس_كور_بيانات_ساورسيس": "pynetbox.models.core.DataSources",
    "بينيتبوكس_موديلس_كور_جوبس": "pynetbox.models.core.Jobs",
    "بينيتبوكس_موديلس_كور_وبجيكت_تشانجيس": "pynetbox.models.core.ObjectChanges",
    "بينيتبوكس_موديلس_وسيرس_بيرميسيونس": "pynetbox.models.users.Permissions",
    "بينيتبوكس_موديلس_وسيرس_وسيرس": "pynetbox.models.users.Users",
    "بينيتبوكس_موديلس_ويريليس_ويريليس_لانس": "pynetbox.models.wireless.WirelessLans",
    "بينيتبوكس_موديلس_يبام_اجريجاتيس": "pynetbox.models.ipam.Aggregates",
    "بينيتبوكس_موديلس_يبام_اسن_رانجيس": "pynetbox.models.ipam.AsnRanges",
    "بينيتبوكس_موديلس_يبام_بريفيكسيس": "pynetbox.models.ipam.Prefixes",
    "بينيتبوكس_موديلس_يبام_فلان_جراوبس": "pynetbox.models.ipam.VlanGroups",
    "بينيتبوكس_موديلس_يبام_فلانس": "pynetbox.models.ipam.Vlans",
    "بينيتبوكس_موديلس_يبام_يب_ادريسيس": "pynetbox.models.ipam.IpAddresses",
    "بينيتبوكس_موديلس_يبام_يب_رانجيس": "pynetbox.models.ipam.IpRanges",
    "بينيتبوكس_موديلس_يكستراس_إعداد_كونتيكستس": "pynetbox.models.extras.ConfigContexts",
    "بينيتبوكس_يكستينسيونس_برانتشينج_برانتش_يفينتس": "pynetbox.extensions.branching.BranchEvents",
    "بينيتبوكس_يكستينسيونس_برانتشينج_برانتشابل_موديلس": "pynetbox.extensions.branching.BranchableModels",
    "بينيتبوكس_يكستينسيونس_برانتشينج_برانتشيس": "pynetbox.extensions.branching.Branches",
    "بينيتبوكس_يكستينسيونس_برانتشينج_برانتشيس_ارتشيف": "pynetbox.extensions.branching.Branches.archive",
    "بينيتبوكس_يكستينسيونس_برانتشينج_برانتشيس_تزامن": "pynetbox.extensions.branching.Branches.sync",
    "بينيتبوكس_يكستينسيونس_برانتشينج_برانتشيس_ريفيرت": "pynetbox.extensions.branching.Branches.revert",
    "بينيتبوكس_يكستينسيونس_برانتشينج_برانتشيس_ميرج": "pynetbox.extensions.branching.Branches.merge",
    "بينيتبوكس_يكستينسيونس_برانتشينج_برانتشينج_يكستينسيون": "pynetbox.extensions.branching.BranchingExtension",
    "بينيتبوكس_يكستينسيونس_برانتشينج_تشانجيس": "pynetbox.extensions.branching.Changes",
    "بينيتبوكس_يكستينسيونس_كوستوم_وبجيكتس_ستشيما_ابلي": "pynetbox.extensions.custom_objects.schema_apply",
    "بينيتبوكس_يكستينسيونس_كوستوم_وبجيكتس_ستشيما_بريفيو": "pynetbox.extensions.custom_objects.schema_preview",
    "بينيتبوكس_يكستينسيونس_كوستوم_وبجيكتس_كوستوم_وبجيكت": "pynetbox.extensions.custom_objects.CustomObject",
    "بينيتبوكس_يكستينسيونس_كوستوم_وبجيكتس_كوستوم_وبجيكت_أنواع": "pynetbox.extensions.custom_objects.CustomObjectTypes",
    "بينيتبوكس_يكستينسيونس_كوستوم_وبجيكتس_كوستوم_وبجيكت_نوع_فيلدس": "pynetbox.extensions.custom_objects.CustomObjectTypeFields",
    "بينيتبوكس_يكستينسيونس_كوستوم_وبجيكتس_كوستوم_وبجيكتس_يكستينسيون": "pynetbox.extensions.custom_objects.CustomObjectsExtension",
    "بينيتبوكس_يكستينسيونس_كوستوم_وبجيكتس_لينكيد_وبجيكتس": "pynetbox.extensions.custom_objects.LinkedObjects",
}

PYNETBOX_CONSTS = {
    "بينيتبوكس_كور_ابي_TOKEN_بريفيكس": "pynetbox.core.api.TOKEN_PREFIX",
    "بينيتبوكس_كور_كويري_TOKEN_بريفيكس": "pynetbox.core.query.TOKEN_PREFIX",
}

IMPORT_MODULES = ['pynetbox', 'pynetbox.core.api', 'pynetbox.core.app', 'pynetbox.core.endpoint', 'pynetbox.core.extension', 'pynetbox.core.query', 'pynetbox.core.response', 'pynetbox.core.util', 'pynetbox.extensions.branching', 'pynetbox.extensions.custom_objects', 'pynetbox.models.circuits', 'pynetbox.models.core', 'pynetbox.models.dcim', 'pynetbox.models.extras', 'pynetbox.models.ipam', 'pynetbox.models.users', 'pynetbox.models.virtualization', 'pynetbox.models.wireless']
IMPORT_CHECK = r"(?<![\w.])(?:pynetbox)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYNETBOX_HELP = [
    "# pynetbox - مكتبة pynetbox للغة APL",
]

_PYNETBOX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pynetbox_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYNETBOX_CONSTS:
        return PYNETBOX_CONSTS[word]
    if word in PYNETBOX_FUNCS:
        return PYNETBOX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYNETBOX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYNETBOX_TOKEN.sub(_pynetbox_replace, text)
