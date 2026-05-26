import threading
from app.services.open_router_provider import OpenRouterProvider
from app.core.config import API_KEY

class AIRouter:

    def __init__(self):
        # Lista de modelos ordenados por prioridad
        self.models = [
            "deepseek/deepseek-chat-v3-0324", 
            "qwen/qwen3-32b", 
            "meta-llama/llama-3.3-70b-instruct",
            "anthropic/claude-3.7-sonnet"
        ]

    def _worker(self, provider, promt, model, result_container):
        """Función interna que ejecutará el hilo de fondo."""
        try:
            result_container['response'] = provider.generate(promt, model)
        except Exception as e:
            result_container['error'] = e

    def generate(self, promt: str, i: int = 0, timeout_seconds: float = 100) -> str:       
        # Caso base: Si ya recorrimos todos los modelos disponibles
        if i >= len(self.models):
            print("ERROR: Todos los modelos del proveedor fallaron o excedieron el timeout.")
            return ""

        current_model = self.models[i]
        print(f"Intentando con el modelo: {current_model}")

        provider = OpenRouterProvider(API_KEY)
        
        # Contenedor mutable para extraer la respuesta fuera del hilo
        result = {'response': None, 'error': None}
        
        # Creamos y lanzamos el hilo para la petición del LLM
        thread = threading.Thread(
            target=self._worker, 
            args=(provider, promt, current_model, result)
        )
        thread.daemon = True  # Permite que el hilo se cierre si el programa principal muere
        thread.start()
        
        # Esperamos solo los segundos configurados en el timeout
        thread.join(timeout=timeout_seconds)

        # ESCENARIO 1: El hilo sigue vivo (Significa que tardó más del timeout)
        if thread.is_alive():
            print(f"TIMEOUT: {current_model} tardó más de {timeout_seconds}s. Pasando al siguiente...")
            return self.generate(promt, i + 1, timeout_seconds)

        # ESCENARIO 2: Hubo un error interno en la petición (API caída, mala auth, etc.)
        if result['error'] is not None:
            print(f"ERROR en {current_model}: {result['error']}. Pasando al siguiente...")
            return self.generate(promt, i + 1, timeout_seconds)

        # ESCENARIO 3: Todo salió bien y regresó a tiempo
        if result['response']:
            return result['response']

        # Backup por si acaso regresa vacío
        return self.generate(promt, i + 1, timeout_seconds)