from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        resource = f"\\\\{context.params['System']}\\{context.params['Namespace']}"

        # Build the params dictionary with required prefixes
        params_dict = {
            "Architecture": context.params["Architecture"],
            "System": context.params["System"],
            "Namespace": context.params["Namespace"],
            "Query": context.params["Query"],
            "Resource": resource,
        }

        return context.main_menu.modulesv2.generate_script_bof(
            module=context.module,
            params=params_dict,
            obfuscate=context.obfuscate,
        )
