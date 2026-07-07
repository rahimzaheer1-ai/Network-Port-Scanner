Simple Network Port Scanner
A lightweight Python script that scans a specific list of common network ports on a target host to check if they are open or closed.

Features

Standard Library: Built entirely with Python's built-in socket and datetime modules.

Timeout Protection: Uses a 0.5-second connection timeout per port to prevent hanging.

Error Handling: Gracefully handles unresolved hostnames or invalid domains.

Target List: Specifically targets common web and administrative ports (21, 22, 80, 139, 443, 8080).

Prerequisites

Python 3.x

How It Works

Finds the target: The script takes the website name (like localhost) and finds its internet IP address.

Checks the ports: It goes through your list of ports one by one.

Tests the connection: It knocks on each port's door using a built-in Python tool connect_ex.

Reports the result: If the door opens (returns a 0), it prints "OPEN". If the door is locked or ignores the knock, it prints "Closed".
