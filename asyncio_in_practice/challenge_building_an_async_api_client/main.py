import asyncio
import httpx
import nest_asyncio

nest_asyncio.apply()

# Fetching a single comment with rate limiting and error handling
async def fetch_comment(client, semaphore, comment_id):
    async with semaphore:  # Using the semaphore
        try:
            response = await asyncio.wait_for(
                client.get(
                    f"https://jsonplaceholder.typicode.com/comments/{comment_id}"
                ),
                timeout=3.0,
            )
            data = response.json()
            return f"[Post {data['postId']}] {data['name']} by {data['email']}"
        except (asyncio.TimeoutError, Exception):
            return f"Comment {comment_id} failed"

async def main():
    semaphore = asyncio.Semaphore(5)

    async with httpx.AsyncClient() as client:
        results = await asyncio.gather(
            *[
                fetch_comment(client, semaphore, comment_id)
                for comment_id in range(1, 16)
            ]
        )

    for result in results:
        print(result)

asyncio.run(main())