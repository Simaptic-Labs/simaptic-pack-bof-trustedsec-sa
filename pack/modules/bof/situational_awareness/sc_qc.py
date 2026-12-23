import base64

from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult
from simaptic.server.utils.bof_packer import process_arguments


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        arch = context.params.get("Architecture", "x64")
        bof_file = context.module.bof.x86 if arch == "x86" else context.module.bof.x64
        bof_data = base64.b64encode(context.read_source_bytes(bof_file)).decode()

        hostname = context.params.get("Hostname", "")
        servicename = context.params.get("ServiceName", "")

        hex_data = process_arguments(
            context.module.bof.format_string, [hostname, servicename]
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
