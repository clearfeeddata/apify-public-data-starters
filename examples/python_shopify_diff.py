import os
from apify_client import ApifyClient


def main() -> None:
    token = os.environ["APIFY_TOKEN"]
    client = ApifyClient(token)

    run = client.actor("clearfeeddata/shopify-public-catalog-tracker").call(
        run_input={
            "storeDomains": [
                "brooklinen.com",
                "allbirds.com",
                "https://brooklinen.com/collections/sheets",
            ],
            "onlyOnSale": True,
            "onlyInStock": True,
            "maxItemsPerStore": 15,
            "maxItems": 30,
        }
    )

    for row in client.dataset(run["defaultDatasetId"]).iterate_items():
        print(
            f"{row['storeDomain']} | {row['title']} ({row['variantTitle']}) | "
            f"{row['price']} {row['currency']} ({row['discountPct']}% off) | {row['variantUrl']}"
        )


if __name__ == "__main__":
    main()
