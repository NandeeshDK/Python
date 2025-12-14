# Server configurations dictionary
server_config = {
    'server1': {'ip': '192.168.1.1', 'port': 8080, 'status': 'active'},
    'server2': {'ip': '192.168.1.2', 'port': 8000, 'status': 'inactive'},
    'server3': {'ip': '192.168.1.3', 'port': 9000, 'status': 'active'}
}
inner_dict = server_config['server1'] 
print(inner_dict)
print(inner_dict['ip'])
print(inner_dict['port'])
print(inner_dict['status'])
print(server_config['server1']['ip'])







# # Retrieving information
# def get_server_status(server_name):
#     return server_config.get(server_name, {}).get('status', 'Server not found')
print("running funcation from abi")
def get_server_status(server_name):
     return server_config[server_name]['status']

server_name=input(" enter the server1 or 2 or 3 to get the status \n")
status = get_server_status(server_name)
print(f"{server_name} status: {status}")



