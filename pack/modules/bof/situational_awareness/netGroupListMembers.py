from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        params_dict = {
            "Architecture": context.params["Architecture"],
            "Setting": "1",
            "Domain": context.params["Domain"],
            "Group ": context.params["Group"],
        }

        return context.main_menu.modulesv2.generate_script_bof(
            module=context.module,
            params=params_dict,
            obfuscate=context.obfuscate,
        )
