import base64
import shlex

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

        # Pass quoted-empty strings directly to process_arguments so shlex.split
        # preserves slen=1 (null-terminator only). module_service's empty→" "
        # substitution would produce slen=2, breaking the BOF's slen==1 branch
        # (enumerate all services) and OpenSCManagerA local-machine resolution.
        hn = shlex.quote(hostname) if hostname else '""'
        sn = shlex.quote(servicename) if servicename else '""'

        hex_data = process_arguments(context.module.bof.format_string, f"{hn} {sn}")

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
