import os
import asyncio
from pathlib import Path

import cognee
# from sources.notion import notion_databases


PROJECT_ROOT: Path = Path(__file__).resolve().parents[1]

async def main():
    # Create a clean slate for cognee -- reset data and system state
    # await cognee.forget(everything=True)

    # Store content in memory (ingests, builds knowledge graph, enriches)
    text = "Cognee turns documents into AI memory."
    await cognee.remember(text, dataset_name="poc")

    # # Notion Database
    # databases = [{"id": "26b70dba596880fa8798eea86b88cf56", "use_name": "Test Feed Database"}]
    # notion_source = notion_databases(database_ids=databases)
    # texts = []
    # for resource in notion_source.resources.values():
    #     for row in resource:
    #         texts.append(str(row))
    # await cognee.remember(texts, dataset_name="notion_data")

    # Retrieve from memory
    results = await cognee.recall(
        dataset_ids="poc",
        query_text="What does Cognee do?"
    )

    # # Retrieve from Notion data
    # notion_results = await cognee.recall(
    #     query_text="What issues do the recent AWS blog articles discuss?"
    # )

    # Visualize
    visualize_graph_path = os.path.join(
        PROJECT_ROOT, ".artifacts", "knowledge_graph.html"
    )
    print(visualize_graph_path)
    await cognee.visualize_graph(visualize_graph_path, dataset="poc")

    # Print
    print("\n--- Cognee: what does Cognee do ---")
    for result in results:
        print(result.text)

    # # Print Notion recall
    # print("\n--- Notion: recent AWS blog issues ---")
    # for result in notion_results:
    #     print(result.text)

if __name__ == '__main__':
    asyncio.run(main())
