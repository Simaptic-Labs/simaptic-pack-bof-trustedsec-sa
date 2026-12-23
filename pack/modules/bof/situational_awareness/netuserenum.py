import base64

from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult
from simaptic.server.utils.bof_packer import process_arguments


def _flag(value) -> int:
    """Translate a True/False option (arrives as a bool, but tolerate strings)
    into the 1/0 int the netuserenum BOF reads."""
    return 1 if str(value).lower() in ("true", "1") else 0


# UserFilter labels map to the numeric account filter the netuserenum BOF reads.
_USER_FILTER = {
    "All users": 1,
    "Locked out": 2,
    "Disabled": 3,
    "Active accounts only": 4,
}


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        arch = context.params.get("Architecture", "x64")
        bof_file = context.module.bof.x86 if arch == "x86" else context.module.bof.x64
        bof_data = base64.b64encode(context.read_source_bytes(bof_file)).decode()

        # UseDomain is exposed as True/False and UserFilter as descriptive labels;
        # both are translated to the integers the BOF reads (1=domain/0=local,
        # and the 1-4 account filter).  i=useDomain(1/0), i=userFilter(1-4)
        use_domain = _flag(context.params.get("UseDomain", False))
        user_filter = _USER_FILTER.get(context.params.get("UserFilter", "All users"), 1)

        hex_data = process_arguments(
            context.module.bof.format_string, [use_domain, user_filter]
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
