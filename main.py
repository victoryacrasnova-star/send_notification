import asyncio

async def send_notification(user, delay):
    """имитация отправки уведомлений."""
    print(f"Пользователю {user} отправляется уведомление.")
    await asyncio.sleep(delay)
    print(f"Пользователю {user} отправлено уведомление.")

async def main():
    """список пользователей, функция отправки уведомлений."""
    users = [
        ('Маша', 1),
        ('Руслан', 3),
        ('Людмила', 5),
        ('Павел', 2),
        ('Анастасия', 4)
    ]

    list = []

    for name, delay in users:
        task = asyncio.create_task(send_notification(name, delay))
        list.append(task)

    await asyncio.gather(*list)

if __name__ == "__main__":
    asyncio.run(main())