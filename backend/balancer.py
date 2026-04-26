# balancer.py

servers = ["Server 1", "Server 2", "Server 3"]
current_index = 0

def round_robin():
    global current_index
    server = servers[current_index]
    current_index = (current_index + 1) % len(servers)
    return server

def balance_load(predicted_memory):
    server = round_robin()

    if predicted_memory > 70:
        return f"High Load → Redirected to {server} (Round Robin)"
    else:
        return f"Normal Load → Assigned to {server} (Round Robin)"
