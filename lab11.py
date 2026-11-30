# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket


async def gather_doubled(numbers):
    # Outline (write your plan here first):
    # Firstly, I will begin by making an async function that takes a number and doubles it.
    # Then I will create a coroutine for each number in the list, and use async.gather to run
    # all coroutines at the same time. Lastly, the result is returned. 
    # TODO (Part 1, async): run one async task per number that returns n * 2, all
    #   CONCURRENTLY with asyncio.gather, and return the results as a list in the same
    #   order as `numbers`.
    async def double(n):
        return n * 2
    coros = [double(n) for n in numbers]
    results = await asyncio.gather(*coros)
    return results


async def fastest(jobs):
    # Outline:
    # To begin, I will make an async functiomn that takes a label and a delay.
    # The async function should sleep and wait asynchnronously for the delay, and then
    # return the label. Next a coroutine is make for each job in the list. Additionally,
    # asyncio.as_completed is used to process all of the jobs concurrently,
    # and the first job completed is returned at the end.

    # TODO (Part 2, async): `jobs` is a list of (label, delay) pairs. Start them all
    #   concurrently - each one just does `await asyncio.sleep(delay)` - and return the
    #   label of the FIRST job to finish. (Hint: asyncio.as_completed.)
    async def run_job(label, delay):
        await asyncio.sleep(delay)
        return label

    coros = [run_job(label, delay) for label, delay in jobs]
    for coro in asyncio.as_completed(coros):
        label = await coro
    
        return label


def echo_once(host, port, message):
    # Outline:
    # To start, I must create a TCP socket, and then connect to the server through
    # the host and port. The message should be encoded in bytes first. Then the message is sent 
    # through the socket, the servers response is received and the  decoded response is 
    # is turned into a string.
    # Lastly, the decode response is returned.
    # TODO (Part 3, sockets): open a TCP socket and connect to (host, port). Send
    #   `message` (encode it to bytes first), receive the server's reply, and return it
    #   as a string. (Hint: socket.socket, .connect, .sendall, .recv, .decode.)
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:

        client.connect((host, port))
        client.sendall(message.encode())
        response = client.recv(1024)
        return response.decode()
    


def main():
    # Optional scratch space - try the async parts here, e.g.:
    print(asyncio.run(gather_doubled([1, 2, 3, 4])))   # [2, 4, 6, 8]
    print(asyncio.run(fastest([("A", 0.06), ("B", 0.02), ("C", 0.04)])))   # "B"
   
    


if __name__ == "__main__":
    main()
