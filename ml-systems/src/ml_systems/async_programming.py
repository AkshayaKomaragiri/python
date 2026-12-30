import asyncio


async def fetch_data(delay, id):
    print("fetching data... id", id)
    await asyncio.sleep(delay)
    return {"data":"some data", "id": id}

#coroutine function
async def main():
    #################################################
    # print("Start of main coroutine")
    # task1 = fetch_data(2, 1)
    # task2 = fetch_data(2,2)

    # result1 = await task1
    # print(f"recieved result: {result1}")
    # result2 = await task2
    # print(f"recieved result: {result2}")
    # print("end of main coroutine")
    ##################################################
                    #TASKS
# ########################################################
#     task1 = asyncio.create_task(fetch_data(1,2))
#     task2 = asyncio.create_task(fetch_data(2,3))
#     task3 = asyncio.create_task(fetch_data(3,1))

#     result1 = await task1
#     result2 = await task2
#     result3 = await task3

#     print(result1, result2, result3)
# #Run the main coroutine


############### USING GATHER ##########################

    # results = await asyncio.gather(fetch_data(1,2),fetch_data(1,2),fetch_data(2,3))
    # for result in results:
    #     print(result)

############### TASK GROUP #########################
    tasks = []
    async with asyncio.TaskGroup() as tg:
        for i,sleep_time in enumerate([2,1,3], start = 1):
            task = tg.create_task(fetch_data(i,sleep_time))
            tasks.append(task)

    results = [task.result() for task in tasks]

    for result in results:
        print(result)


asyncio.run(main())