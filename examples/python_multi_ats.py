import os
from apify_client import ApifyClient


def main() -> None:
    token = os.environ["APIFY_TOKEN"]
    client = ApifyClient(token)

    run = client.actor("clearfeeddata/multi-ats-public-jobs-feed").call(
        run_input={
            "targets": [
                "https://jobs.ashbyhq.com/ramp",
                "https://boards.greenhouse.io/coinbase",
                "https://jobs.lever.co/palantir",
                "https://careers.smartrecruiters.com/BoschGroup",
                "https://salesforce.wd12.myworkdayjobs.com/External_Career_Site",
            ],
            "onlyWithSalary": False,
            "maxItemsPerTarget": 5,
            "maxItems": 25,
        }
    )

    for item in client.dataset(run["defaultDatasetId"]).iterate_items():
        salary = (
            f"{item['salaryMin']}-{item['salaryMax']} {item['salaryCurrency']}/{item['salaryInterval']}"
            if item.get("salaryMin") is not None
            else "undisclosed"
        )
        print(f"[{item['source']}] {item['companySlug']} | {item['title']} | {item['remoteType']} | {salary}")


if __name__ == "__main__":
    main()
