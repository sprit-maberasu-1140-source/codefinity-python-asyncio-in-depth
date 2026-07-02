import asyncio
import httpx
import nest_asyncio

nest_asyncio.apply()

# Fetching user details
async def fetch_user(client, user_id):
    response = await client.get(
        f"https://jsonplaceholder.typicode.com/users/{user_id}"
    )
    data = response.json()
    return {"name": data["name"], "email": data["email"]}

# Fetching the number of posts for a user
async def fetch_post_count(client, user_id):
    response = await client.get(
        f"https://jsonplaceholder.typicode.com/posts?userId={user_id}"
    )
    posts = response.json()
    return len(posts)

# Fetching a combined user summary
async def fetch_user_summary(client, user_id):
    user, post_count = await asyncio.gather(
        fetch_user(client, user_id),
        fetch_post_count(client, user_id),
    )
    return f"{user['name']} ({user['email']}) – {post_count} posts"

async def main():
    async with httpx.AsyncClient() as client:
        summaries = await asyncio.gather(
            *[fetch_user_summary(client, user_id) for user_id in range(1, 6)]
        )

    for summary in summaries:
        print(summary)

asyncio.run(main())