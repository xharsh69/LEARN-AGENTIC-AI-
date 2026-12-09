from langchain_tavily import TavilySearch


def Searchtool():
    tool = TavilySearch(
        max_results=2,
        topic="news",
        search_depth="basic")

    return tool



