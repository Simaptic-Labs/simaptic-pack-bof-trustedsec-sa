import base64

from simaptic.server.core.exceptions import ModuleValidationException
from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult
from simaptic.server.utils.bof_packer import process_arguments


def _flag(value) -> int:
    """Translate a True/False option (arrives as a bool, but tolerate strings)
    into the 1/0 short the netuse BOF reads."""
    return 1 if str(value).lower() in ("true", "1") else 0


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        arch = context.params.get("Architecture", "x64")
        bof_file = context.module.bof.x86 if arch == "x86" else context.module.bof.x64
        bof_data = base64.b64encode(context.read_source_bytes(bof_file)).decode()

        devicename = context.params.get("DeviceName", "")
        persist = _flag(context.params.get("Persist", False))
        force = _flag(context.params.get("Force", False))

        if not devicename:
            raise ModuleValidationException(
                "DeviceName is required (e.g. Z: or \\\\server\\share)."
            )

        # Custom generator required because the standard non-custom path cannot
        # inject the synthetic dispatch integer the netuse BOF reads first.  The
        # BOF calls WNetCancelConnection2W (wide), so strings are packed UTF-16LE (Z).
        # Persist/Force are exposed as True/False and translated to 1/0 shorts.
        # s=cmd(3=DELETE), Z=devicename(required), s=persist(1/0), s=force(1/0)
        hex_data = process_arguments(
            context.module.bof.format_string, ["3", devicename, persist, force]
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
