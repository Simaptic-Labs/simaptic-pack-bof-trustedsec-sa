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

        devicename = context.params.get("DeviceName", "")

        # Custom generator required because the standard non-custom path cannot
        # inject the synthetic dispatch integer the netuse BOF reads first.  The
        # BOF calls WNetEnumResourceW (wide), so strings are packed UTF-16LE (Z).
        # s=cmd(2=LIST), Z=devicename (empty → BOF lists all connections)
        hex_data = process_arguments(
            context.module.bof.format_string, ["2", devicename]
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
