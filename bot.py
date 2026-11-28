Microsoft Windows [Version 10.0.19045.6456]
(c) Корпорация Майкрософт (Microsoft Corporation). Все права защищены.

C:\Users\USER>cd desktor
Системе не удается найти указанный путь.

C:\Users\USER>cd desktop

C:\Users\USER\Desktop>python bot.py
Бот запущен! Считаю сообщения!
Сервер для сайта запущен на порту 8080!
Traceback (most recent call last):
  File "C:\Users\USER\Desktop\bot.py", line 94, in <module>
    asyncio.run(main())
    ~~~~~~~~~~~^^^^^^^^
  File "C:\Users\USER\AppData\Local\Python\pythoncore-3.14-64\Lib\asyncio\runners.py", line 205, in run
    return runner.run(main)
           ~~~~~~~~~~^^^^^^
  File "C:\Users\USER\AppData\Local\Python\pythoncore-3.14-64\Lib\asyncio\runners.py", line 128, in run
    return self._loop.run_until_complete(task)
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "C:\Users\USER\AppData\Local\Python\pythoncore-3.14-64\Lib\asyncio\base_events.py", line 720, in run_until_complete
    return future.result()
           ~~~~~~~~~~~~~^^
  File "C:\Users\USER\Desktop\bot.py", line 88, in main
    await asyncio.gather(
    ...<2 lines>...
    )
  File "C:\Users\USER\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages\aiogram\dispatcher\dispatcher.py", line 739, in start_polling
    await asyncio.gather(*done)
  File "C:\Users\USER\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages\aiogram\dispatcher\dispatcher.py", line 472, in _polling
    user = await bot.me()
           ^^^^^^^^^^^^^^
  File "C:\Users\USER\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages\aiogram\client\bot.py", line 401, in me
    self._me = await self.get_me()
               ^^^^^^^^^^^^^^^^^^^
  File "C:\Users\USER\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages\aiogram\client\bot.py", line 1861, in get_me
    return await self(call, request_timeout=request_timeout)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\USER\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages\aiogram\client\bot.py", line 545, in __call__
    return await self.session(self, method, timeout=request_timeout)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\USER\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages\aiogram\client\session\base.py", line 268, in __call__
    return cast(TelegramType, await middleware(bot, method))
                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\USER\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages\aiogram\client\session\aiohttp.py", line 243, in make_request
    raise error from None
aiogram.exceptions.TelegramNetworkError: HTTP Client says - ClientConnectorError: Cannot connect to host api.telegram.org:443 ssl:default [Превышен таймаут семафора]

C:\Users\USER\Desktop>python bot.py
Бот запущен! Считаю сообщения!
Сервер для сайта запущен на порту 8080!
Failed to fetch updates - TelegramNetworkError: HTTP Client says - ServerDisconnectedError: Server disconnected
Sleep for 1.000000 seconds and try again... (tryings = 0, bot id = 9203825017)
Traceback (most recent call last):
  File "C:\Users\USER\AppData\Local\Python\pythoncore-3.14-64\Lib\asyncio\runners.py", line 128, in run
    return self._loop.run_until_complete(task)
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "C:\Users\USER\AppData\Local\Python\pythoncore-3.14-64\Lib\asyncio\base_events.py", line 720, in run_until_complete
    return future.result()
           ~~~~~~~~~~~~~^^
  File "C:\Users\USER\Desktop\bot.py", line 88, in main
        response.headers['Access-Control-Allow-Headers'] = 'Content-Type'
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ...<2 lines>...
    async def start_server():
    ^^^^^
  File "C:\Users\USER\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages\aiogram\dispatcher\dispatcher.py", line 729, in start_polling
    done, pending = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\USER\AppData\Local\Python\pythoncore-3.14-64\Lib\asyncio\tasks.py", line 432, in wait
    return await _wait(fs, timeout, return_when, loop)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\USER\AppData\Local\Python\pythoncore-3.14-64\Lib\asyncio\tasks.py", line 521, in _wait
    await waiter
asyncio.exceptions.CancelledError

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "C:\Users\USER\Desktop\bot.py", line 94, in <module>
    app.router.add_get('/api/top', handle_top)
    ^^^^^^^^^^^^^^^^^^^
  File "C:\Users\USER\AppData\Local\Python\pythoncore-3.14-64\Lib\asyncio\runners.py", line 205, in run
    return runner.run(main)
           ~~~~~~~~~~^^^^^^
  File "C:\Users\USER\AppData\Local\Python\pythoncore-3.14-64\Lib\asyncio\runners.py", line 133, in run
    raise KeyboardInterrupt()
KeyboardInterrupt
^C
C:\Users\USER\Desktop>python bot.py
Бот запущен! Считаю сообщения!
Сервер для сайта запущен на порту 8080!
Failed to fetch updates - TelegramNetworkError: HTTP Client says - Request timeout error
Sleep for 1.000000 seconds and try again... (tryings = 0, bot id = 9203825017)
Failed to fetch updates - TelegramNetworkError: HTTP Client says - ClientConnectorError: Cannot connect to host api.telegram.org:443 ssl:default [Указанное сетевое имя более недоступно]
Sleep for 1.386777 seconds and try again... (tryings = 1, bot id = 9203825017)
