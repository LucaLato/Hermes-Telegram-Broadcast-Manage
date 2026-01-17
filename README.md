# Telegram Broadcast Manager

## Overview
Telegram Broadcast Manager is a desktop GUI application designed to automate the distribution of messages across multiple Telegram groups. Developed in Python, this project serves as a practical implementation of asynchronous programming within a synchronous graphical user interface environment.

The application leverages the **Telethon** library to interact with Telegram's MTProto API and utilizes **Tkinter** for the frontend. A key engineering challenge addressed in this project is the integration of `asyncio` event loops with the blocking `tkinter` main loop using daemon threading.

## Technical Architecture
The application is built upon a multi-threaded architecture to ensure interface responsiveness during network operations:

* **Main Thread:** Handles the Tkinter GUI rendering and user event processing.
* **Worker Thread (Daemon):** Runs a separate `asyncio` event loop. This loop manages the Telegram client connection, message dispatching, and rate-limiting logic.

This separation of concerns prevents the application from freezing (Application Not Responding) while performing blocking network I/O operations or waiting for API rate limits.

## Key Features
* **Asynchronous I/O:** Non-blocking message dispatching using Python's `asyncio`.
* **Rate Limiting Compliance:** User-configurable delays between messages and loop cycles to adhere to API usage limits.
* **Message Randomization:** Support for multiple message templates to vary content and reduce automated pattern detection.
* **Session Management:** Persistent login sessions using `Telethon` session files.
* **Real-time Logging:** In-app console for monitoring transmission status and debugging errors.

## Prerequisites
* Python 3.8 or higher
* A Telegram API ID and API Hash (obtainable from https://my.telegram.org)

## Installation

1.  **Clone the repository**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/Telegram-Broadcast-Manager.git](https://github.com/YOUR_USERNAME/Telegram-Broadcast-Manager.git)
    cd Telegram-Broadcast-Manager
    ```

2.  **Install dependencies**
    It is recommended to use a virtual environment.
    ```bash
    pip install -r requirements.txt
    ```
    *(Note: If `requirements.txt` is missing, install manually via: `pip install telethon`)*

## Usage

1.  **Launch the Application**
    Since the file has a `.pyw` extension, it can be run without a console window.
    ```bash
    python main.pyw
    ```
    Alternatively, on Windows systems, you can simply double-click the `main.pyw` file.

2.  **Authentication**
    Enter your `API ID` and `API Hash` in the configuration panel. These credentials are required to authorize the client with Telegram servers.

3.  **Configuration**
    * **Group List:** Input the exact names of the target groups (one per line).
    * **Messages:** Input the message content. Use the separator `-----` to define multiple message variations.
    * **Timing:** Set the delay (in seconds) between individual messages and the pause (in minutes) between full broadcast cycles.

4.  **Execution**
    Click "AVVIA" to initialize the client and begin the broadcast loop. The log panel will provide real-time feedback on the process.

## Disclaimer and Ethical Use
This software is developed for educational purposes to demonstrate Python GUI and network programming concepts.

* **Terms of Service:** Users are responsible for ensuring their usage complies with Telegram's Terms of Service.
* **Anti-Spam:** This tool should not be used for unsolicited spamming or harassment. The developer assumes no liability for account restrictions or bans resulting from the misuse of this software.

## License
This project is licensed under the MIT License. See the LICENSE file for details.