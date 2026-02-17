import psutil

def check_port(port):
    for conn in psutil.net_connections():
        if conn.laddr.port==port:
            return True, conn.pid
        
    return False, None