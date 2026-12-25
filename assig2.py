import asyncio
from pysnmp.hlapi.v1arch.asyncio import (
    SnmpDispatcher,
    CommunityData,
    UdpTransportTarget,
    ObjectType,
    ObjectIdentity,
    OctetString,
    get_cmd,
    set_cmd,
)

SYS_NAMES = {
    1: "sysDescr",
    2: "sysObjectID",
    3: "sysUpTime",
    4: "sysContact",
    5: "sysName",
    6: "sysLocation",
}


async def make_target(ip):
    return await UdpTransportTarget.create((ip, 161), timeout=2.0, retries=1)


async def snmp_get(dispatcher, target, community, oid, with_type=False):
    error_indication, error_status, error_index, var_binds = await get_cmd(
        dispatcher,
        CommunityData(community, mpModel=1),
        target,
        ObjectType(ObjectIdentity(oid)),
    )
    if error_indication:
        return f"Error: {error_indication}"
    if error_status:
        return f"Error: {error_status.prettyPrint()} at {error_index}"

    value = var_binds[0][1]
    if with_type:
        type_name = value.__class__.__name__
        if type_name in ("Integer32", "Integer"):
            type_name = "INTEGER"
        return f"{type_name}: {value.prettyPrint()}"
    return value.prettyPrint()


async def snmp_set(dispatcher, target, community, oid, value):
    error_indication, error_status, error_index, var_binds = await set_cmd(
        dispatcher,
        CommunityData(community, mpModel=1),
        target,
        ObjectType(ObjectIdentity(oid), OctetString(value)),
    )
    if error_indication:
        return f"Error: {error_indication}"
    if error_status:
        return f"Error: {error_status.prettyPrint()} at {error_index}"
    return var_binds[0][1].prettyPrint()


async def get_system_information(dispatcher, target, community="public"):
    for x in range(1, 7):
        oid = f"1.3.6.1.2.1.1.{x}.0"
        value = await snmp_get(dispatcher, target, community, oid)
        print(f"{SYS_NAMES[x]}: {oid} -> {value}")


async def set_system_information(dispatcher, target, read_community="public", write_community="private"):
    fields = {
        "1": ("sysContact", "1.3.6.1.2.1.1.4.0"),
        "2": ("sysName", "1.3.6.1.2.1.1.5.0"),
        "3": ("sysLocation", "1.3.6.1.2.1.1.6.0"),
    }
    choice = input("Do you want to set 1.sysContact, 2.sysName, 3.sysLocation? (enter the number): ").strip()
    if choice not in fields:
        print("Invalid choice. Please enter 1, 2, or 3.")
        return

    name, oid = fields[choice]
    print(f"Current {name} value: {await snmp_get(dispatcher, target, read_community, oid)}")
    new_value = input(f"Enter new {name} value: ").strip()
    result = await snmp_set(dispatcher, target, write_community, oid, new_value)
    if result.startswith("Error"):
        print(result)
    print(f"New {name} value: {await snmp_get(dispatcher, target, read_community, oid)}")

TCP_NAMES = {
    1: "RtoAlgorithm",
    2: "RtoMin",
    3: "RtoMax",
    4: "MaxConn",
    5: "ActiveOpens",
    6: "PassiveOpens",
    7: "AttemptFails",
    8: "EstabResets",
    9: "CurrEstab",
    10: "InSegs",
    11: "OutSegs",
    12: "RetransSegs",
    13: "ConnTable",   
    14: "InErrs",
    15: "OutRsts",
}


async def get_tcp_statistics(dispatcher, target, community="public"):
    print("TCP Group: By using snmp2_get()")
    print(f"{'ID':<4}{'Name':<15}Value")
    print("-" * 45)
    for x in range(1, 16):
        if x == 13:  
            print(f"{x:<4}{TCP_NAMES[x]:<15}")
            continue
        oid = f"1.3.6.1.2.1.6.{x}.0"
        value = await snmp_get(dispatcher, target, community, oid, with_type=True)
        print(f"{x:<4}{TCP_NAMES[x]:<15}{value}")

async def main():
    print("Welcome to my SNMP System")
    ip = input("Enter Agent IP: ").strip()
    if not ip:
        print("Invalid IP address.")
        return

    dispatcher = SnmpDispatcher()
    try:
        target = await make_target(ip)
        await get_system_information(dispatcher, target, "public")
        print()
        await get_tcp_statistics(dispatcher, target, "public")

        modify = input("Do you want to modify system information? (yes/no): ").strip().lower()
        if modify == "yes":
            await set_system_information(dispatcher, target)
        else:
            print("Exiting without modifications.")
    finally:
        dispatcher.transport_dispatcher.close_dispatcher()


if __name__ == "__main__":
{
  "links": [
    [
      0,
      1
    ],
    [
      1,
      2
    ],
    [
      2,
      3
    ],
    [
      3,
      4
    ],
    [
      4,
      5
    ],
    [
      5,
      6
    ],
    [
      6,
      7
    ],
    [
      7,
      8
    ],
    [
      8,
      9
    ],
    [
      9,
      0
    ],
    [
      2,
      9
    ],
    [
      5,
      9
    ],
    [
      2,
      6
    ],
    [
      3,
      9
    ],
    [
      4,
      6
    ],
    [
      2,
      7
    ],
    [
      4,
      9
    ],
    [
      3,
      6
    ],
    [
      4,
      6
    ],
    [
      0,
      1
    ],
    [
      3,
      6
    ]
  ],
  "instances": [
    {
      "bid": [
        3,
        4,
        5,
        9,
        2,
        1,
        6,
        0,
        8,
        7
      ],
      "cost": [
        6,
        6,
        4,
        2,
        4,
        2,
        2,
        4,
        6,
        6,
        6,
        6,
        2,
        4,
        6,
        6,
        6,
        4,
        2,
        2,
        2
      ],
      "failed": 13
    },
    {
      "bid": [
        0,
        1,
        8,
        4,
        5,
        7,
        2,
        6,
        3,
        9
      ],
      "cost": [
        2,
        6,
        2,
        2,
        2,
        2,
        2,
        6,
        4,
        2,
        6,
        6,
        2,
        6,
        2,
        4,
        2,
        4,
        4,
        6,
        2
      ],
      "failed": 0
    },
    {
      "bid": [
        5,
        1,
        3,
        6,
        2,
        8,
        4,
        0,
        9,
        7
      ],
      "cost": [
        4,
        2,
        2,
        2,
        6,
        6,
        2,
        4,
        6,
        6,
        2,
        2,
        2,
        6,
        2,
        2,
        2,
        6,
        4,
        4,
        2
      ],
      "failed": 15
    },
    {
      "bid": [
        6,
        7,
        5,
        4,
        2,
        8,
        3,
        0,
        9,
        1
      ],
      "cost": [
        4,
        4,
        4,
        2,
        6,
        4,
        2,
        6,
        2,
        2,
        2,
        4,
        2,
        4,
        2,
        2,
        6,
        6,
        4,
        4,
        6
      ],
      "failed": 15
    }
  ]
}