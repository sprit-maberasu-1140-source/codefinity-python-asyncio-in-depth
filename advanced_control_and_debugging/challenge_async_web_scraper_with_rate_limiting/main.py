import asyncio
import httpx
import nest_asyncio

nest_asyncio.apply()

# Fetching post data with rate limiting and timeout
async def fetch_post(client, semaphore, post_id):
    async with semaphore:
        try:
            response = await asyncio.wait_for(
                client.get(
                    f"https://jsonplaceholder.typicode.com/posts/{post_id}"
                ),
                timeout=4.0,
            )
            data = response.json()
            return {"post_id": post_id, "title": data["title"], "user_id": data["userId"]}
        except Exception:
            return None

# Fetching comment count with rate limiting and timeout
async def fetch_comment_count(client, semaphore, post_id):
    async with semaphore:
        try:
            response = await asyncio.wait_for(
                client.get(
                    f"https://jsonplaceholder.typicode.com/comments?postId={post_id}"
                ),
                timeout=4.0,
            )
            return len(response.json())
        except Exception:
            return 0

# Building a combined report for a single post
async def build_report(client, semaphore, post_id):
    post, comment_count = await asyncio.gather(
        fetch_post(client, semaphore, post_id),
        fetch_comment_count(client, semaphore, post_id),
    )

    if post is None:
        return None

    return f"[User {post['user_id']}] {post['title']} – {comment_count} comments"

async def main():
    semaphore = asyncio.Semaphore(5)

    async with httpx.AsyncClient() as client:
        reports = await asyncio.gather(
            *[build_report(client, semaphore, post_id) for post_id in range(1, 11)]
        )

    for report in reports:
        if report is not None:
            print(report)

asyncio.run(main())