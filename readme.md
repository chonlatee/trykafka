# just try kafka ui

## step
- install docker compose
- install python and use python virtualenv
    - python3 -m venv .venv
    - source .venv/bin/activate
    
## run
- go to browser open localhost:8080
    - create topic
    - create partition
    
- run python3 producer.py
- run python3 tracker.py (tracker group)
- run python3 notification (notification group)