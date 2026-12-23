from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        # The BOF connects to a WMI namespace, not a host; upstream tasklist.cna
        # builds it the same way.
        server = context.params["Server"] or "."
        params_dict = {
            "Architecture": context.params["Architecture"],
            "Namespace": f"\\\\{server}\\root\\cimv2",
        }

        return context.main_menu.modulesv2.generate_script_bof(
            module=context.module,
            params=params_dict,
            obfuscate=context.obfuscate,
        )
