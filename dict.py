myDict = {}
n = 0
instance_dict_array=[
    {
        "name":"instance1",
        "description":"lorem ipsun",
        "tag":"remove"
    },
    {
        "name":"instance2",
        "description":"lorem ipsun",
        "tag":"not remove"
    },
    {
        "name":"instance3",
        "description":"lorem ipsun",
        "tag":"remove"
    },
    {
        "name":"instance4",
        "description":"lorem ipsun",
        "tag":"not remove"
    },
    {
        "name":"instance5",
        "description":"lorem ipsun",
        "tag":"not remove"
    }
]
def filter_intances(dict_array):
    # insert code here
    for i in len(instance_dict_array[]):
        if instance_dict_array["tag"] == "not remove":
            print(instance_dict_array["name"])
            myDict = myDict[n]
            n =+1
    return  myDict