# ============================================================
# FinWise AI - Cache Manager
# ============================================================

from langchain_core.globals import set_llm_cache
from langchain_core.caches import InMemoryCache


def configure_cache(cache_type="Disabled"):
    """
    Configure LangChain cache.
    """

    if cache_type == "InMemoryCache":

        set_llm_cache(InMemoryCache())

        return "InMemoryCache enabled"

    # Disabled
    set_llm_cache(None)

    return "Caching disabled"