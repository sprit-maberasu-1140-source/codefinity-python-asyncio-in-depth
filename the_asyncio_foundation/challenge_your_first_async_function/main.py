import asyncio
import httpx
import nest_asyncio

nest_asyncio.apply()

# Fetching user data from the API
async def fetch_user(client, user_id):
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    response = await client.get(url)
    data = response.json()
    name = data["name"]
    email = data["email"]
    company = data["company"]["name"]
    print(f"{name} | {email} | {company}")

async def main():
    async with httpx.AsyncClient() as client:
        await asyncio.gather(
            fetch_user(client, 1),
            fetch_user(client, 2),
            fetch_user(client, 3),
        )

asyncio.run(main())