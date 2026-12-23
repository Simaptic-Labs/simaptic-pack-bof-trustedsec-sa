import base64

from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult
from simaptic.server.utils.bof_packer import process_arguments

# RecordType labels map to the numeric DNS record type the nslookup BOF reads.
_RECORD_TYPE = {
    "A": 1,
    "NS": 2,
    "CNAME": 5,
    "MX": 15,
    "TXT": 16,
    "AAAA": 28,
}


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        arch = context.params.get("Architecture", "x64")
        bof_file = context.module.bof.x86 if arch == "x86" else context.module.bof.x64
        bof_data = base64.b64encode(context.read_source_bytes(bof_file)).decode()

        target = context.params.get("Target", "")
        server = context.params.get("Server", "")
        # RecordType is exposed as a label (A, AAAA, ...) and translated to the
        # numeric DNS type the BOF reads.  An empty Server packs as slen=1, which
        # the BOF treats as "use the system default DNS server".
        # z=target, z=server(empty→default), s=recordType
        record_type = _RECORD_TYPE.get(context.params.get("RecordType", "A"), 1)

        hex_data = process_arguments(
            context.module.bof.format_string, [target, server, record_type]
        )

        output = context.main_menu.modulesv2.format_bof_output(
            bof_data,
            hex_data,
            context.beacon_language,
            context.obfuscate,
            context.module.bof.entry_point or "go",
        )
        if isinstance(output, ModuleResult):
            return output
        return ModuleResult(data=output)
