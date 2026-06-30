alarm_servo_list = [
    {
        "id": 0,
        "level": 0,
        "en": {
            "description": "No error",
            "cause": "",
            "solution": ""
        }
    },
    {
        "id": 25376,
        "level": 0,
        "en": {
            "description": "Abnormalities in internal servo parameters",
            "cause": "1. Instantaneous drop in control power supply voltage 2. Instantaneous power outage during parameter storage 3. The number of parameter writes within a certain period exceeds the maximum value 4. The software has been updated 5. Servo drive failure",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 21120,
        "level": 0,
        "en": {
            "description": "Programmable logic configuration faults",
            "cause": "1. FPGA and MCU software versions do not match 2. FPGA failure",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 29953,
        "level": 0,
        "en": {
            "description": "FPGA software version too low",
            "cause": "",
            "solution": "Please contact technical support engineer"
        }
    },
    {
        "id": 29954,
        "level": 0,
        "en": {
            "description": "Programmable logic interrupt fault",
            "cause": "1. FPGA failure 2. Abnormal handshake communication between FPGA and MCU 3. Driver internal operation timeout",
            "solution": "If connecting the power for many times, the alarm is still reported, please replace the drive"
        }
    },
    {
        "id": 25377,
        "level": 0,
        "en": {
            "description": "Internal program exceptions",
            "cause": "1.EEPROM failure 2.Servo drive failure",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 21808,
        "level": 0,
        "en": {
            "description": "Parameter storage failure",
            "cause": "1. An exception occurs when writing parameters. 2. An abnormality occurs when reading parameters.",
            "solution": "Reset the parameter and power on again, or please contact technical support engineer"
        }
    },
    {
        "id": 28962,
        "level": 0,
        "en": {
            "description": "Product matching faults",
            "cause": "1. The product number (motor or driver) does not exist 2. The power level of the motor and driver does not match",
            "solution": "1. Check whether the motor parameter matches the motor model in nameplate; 2.Check whether the motor and driver match, otherwise, select the right motor and driver"
        }
    },
    {
        "id": 21574,
        "level": 0,
        "en": {
            "description": "Invalid servo ON command fault",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 28964,
        "level": 0,
        "en": {
            "description": "Absolute position mode product matching fault",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 25378,
        "level": 0,
        "en": {
            "description": "Repeated assignment of DI functions",
            "cause": "1. When assigning DI functions, the same function is repeatedly assigned to multiple DI terminals. 2. The DI function number exceeds the number of DI functions. 3. The DI function is not supported.",
            "solution": "1. Check whether  the same function is assigned to different DI's; 2. Confirm whether the corresponding MCU supports the assigned functionality"
        }
    },
    {
        "id": 25379,
        "level": 0,
        "en": {
            "description": "DO function allocation overrun",
            "cause": "1. The controller is abnormal 2. The communication cable is in poor contact or disconnected 3. The communication cable is not grounded or is poorly grounded",
            "solution": "Check whether the motor and circuit are working properly, or contact technical support engineer"
        }
    },
    {
        "id": 29488,
        "level": 0,
        "en": {
            "description": "Data in the motor encoder ROM is incorrectly checked or parameters are not stored",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 8752,
        "level": 0,
        "en": {
            "description": "Hardware overcurrent",
            "cause": "1. The input command is synchronized with the servo-on or the input command is too fast 2. The braking resistor is too small or short-circuited 3. The motor cable is in poor contact 4. The motor cable is grounded 5. The motor UVW cable is short-circuited 6. The motor is burned out 7. The gain setting is unreasonable and the motor oscillates 8. The encoder wiring is incorrect, aged and corroded, and the encoder plug is loose 9. Driver failure",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 8977,
        "level": 0,
        "en": {
            "description": "DQ axis current overflow fault",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 65288,
        "level": 0,
        "en": {
            "description": "FPGA system sampling operation timeout",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 9024,
        "level": 0,
        "en": {
            "description": "Output shorted to ground",
            "cause": "1. The driver power cable (U V W) is short-circuited to the ground. 2. The motor is short-circuited to the ground. 3. The driver is faulty.",
            "solution": "Please contact technical support engineer"
        }
    },
    {
        "id": 13184,
        "level": 0,
        "en": {
            "description": "UVW phase sequence error",
            "cause": "The U V W phase sequence of the motor does not correspond to the U V W phase sequence of the driver.",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 33922,
        "level": 0,
        "en": {
            "description": "Flying Cars",
            "cause": "1. Wrong U V W phase sequence wiring 2. When powering on, interference signals cause initial phase detection errors of the motor rotor 3. Wrong encoder model or wrong wiring 4. Loose encoder wiring 5. Excessive load",
            "solution": "Please contact technical support engineer"
        }
    },
    {
        "id": 12816,
        "level": 0,
        "en": {
            "description": "Electrical over-voltage in the main circuit",
            "cause": "1. Input voltage level is wrong 2. Braking resistor fails 3. Braking resistor is too large and absorbs energy too slowly",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 12832,
        "level": 0,
        "en": {
            "description": "Main circuit voltage undervoltage",
            "cause": "1. The input power supply voltage is unstable or loses power. 2. The voltage drops significantly during rapid acceleration. 3. The servo driver is faulty.",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 12592,
        "level": 0,
        "en": {
            "description": "Main circuit electrical shortage",
            "cause": "1. Input power supply R S T is missing 2 phases 2. The driver is damaged",
            "solution": "Check the cable connection of power, otherwise, replace the driver"
        }
    },
    {
        "id": 12576,
        "level": 0,
        "en": {
            "description": "Control of electrical undervoltage",
            "cause": "1. The control power supply is unstable or loses power. 2. The control cable has poor contact.",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 33920,
        "level": 0,
        "en": {
            "description": "Overspeed",
            "cause": "1. U V W phase sequence wiring is wrong 2. Overspeed fault judgment threshold is set too small 3. Motor speed overshoots 4. Driver is damaged",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 65296,
        "level": 0,
        "en": {
            "description": "Pulse output overspeed",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 65282,
        "level": 0,
        "en": {
            "description": "Failure to identify angles",
            "cause": "Motor encoder zero calibration failed",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 9040,
        "level": 0,
        "en": {
            "description": "Drive overload",
            "cause": "Motor and driver power do not match",
            "solution": "Replace the driver"
        }
    },
    {
        "id": 29056,
        "level": 0,
        "en": {
            "description": "Motor overload",
            "cause": "1. The load is too heavy, the actual torque exceeds the rated torque, and the machine continues to operate for a long time. 2. Improper gain adjustment causes vibration and swinging motion. The motor vibrates and makes strange noises. 3. The motor wiring is wrong or disconnected. 4. The machine is subject to collision, the machine suddenly becomes heavier, and the machine is distorted. 5. When the brake is not opened, the motor operates. 6. In the wiring of multiple machines, the motor wires are mistakenly connected to other axes and the wiring is incorrect.",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 28961,
        "level": 0,
        "en": {
            "description": "Overheating protection for blocked motors",
            "cause": "1. The motor is mechanically jammed. 2. The driver U V W output has a phase loss or wrong phase sequence.",
            "solution": "Check whether the hardware is working properly, or contact technical support engineer"
        }
    },
    {
        "id": 17168,
        "level": 0,
        "en": {
            "description": "Radiator overheating",
            "cause": "1. The ambient temperature is too high 2. The drive fan is damaged 3. The servo drive internal fault",
            "solution": "Drop the environment temperature, or contact technical support engineer"
        }
    },
    {
        "id": 29571,
        "level": 0,
        "en": {
            "description": "Encoder battery failure",
            "cause": "1. During the power outage, the encoder is not connected to the battery. 2. The encoder battery voltage is too low.",
            "solution": "Connect battery, or contact technical support engineer"
        }
    },
    {
        "id": 29490,
        "level": 0,
        "en": {
            "description": "Encoder multi-turn count error",
            "cause": "Encoder failure",
            "solution": "Replace the motor"
        }
    },
    {
        "id": 29491,
        "level": 0,
        "en": {
            "description": "Encoder multi-turn count overflow",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 29492,
        "level": 0,
        "en": {
            "description": "Encoder interference",
            "cause": "The encoder Z signal is interfered with twice, causing the corresponding angle of the Z signal to change too much.",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 29493,
        "level": 0,
        "en": {
            "description": "External encoder scale failure",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 29494,
        "level": 0,
        "en": {
            "description": "Encoder data abnormalities",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 29495,
        "level": 0,
        "en": {
            "description": "Encoder return checksum exception",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 29496,
        "level": 0,
        "en": {
            "description": "Loss of encoder Z signal",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 34321,
        "level": 0,
        "en": {
            "description": "Excessive position deviation",
            "cause": "1. The motor is not rotating 2. The driver gain is too small 3. H0A.08 is set too small relative to the operating conditions",
            "solution": "Check whether the motor is working properly, or contact technical support engineer"
        }
    },
    {
        "id": 34322,
        "level": 0,
        "en": {
            "description": "Position command too large",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 34323,
        "level": 0,
        "en": {
            "description": "Excessive deviation from fully closed-loop position",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 25380,
        "level": 0,
        "en": {
            "description": "Electronic gear setting overrun",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 25381,
        "level": 0,
        "en": {
            "description": "Wrong parameter setting for fully closed loop function",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 25382,
        "level": 0,
        "en": {
            "description": "Software position upper and lower limits set incorrectly",
            "cause": "The value set in the object dictionary 0x607D-01h is less than the value 0x607D-02h",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 25383,
        "level": 0,
        "en": {
            "description": "Wrong home position offset setting",
            "cause": "The origin offset value is outside the upper and lower limits of the software position.",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 30083,
        "level": 0,
        "en": {
            "description": "Loss of synchronisation",
            "cause": "During synchronous communication, the master station synchronization signal is lost",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 30081,
        "level": 0,
        "en": {
            "description": "Unburned XML configuration file",
            "cause": "Device configuration file not burned",
            "solution": "Burn the XML configuration file"
        }
    },
    {
        "id": 65298,
        "level": 0,
        "en": {
            "description": "Network initialization failure",
            "cause": "1. The FPGA firmware is not burned 2. The device configuration file is not burned 3. Driver failure",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 30082,
        "level": 0,
        "en": {
            "description": "Sync cycle configuration error",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 30084,
        "level": 0,
        "en": {
            "description": "Excessive synchronisation period error",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 25384,
        "level": 0,
        "en": {
            "description": "Fault in crossover pulse output setting",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 65521,
        "level": 0,
        "en": {
            "description": "Zero return timeout fault",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 29570,
        "level": 0,
        "en": {
            "description": "Encoder battery warning",
            "cause": "Battery voltage is lower than 3.0V",
            "solution": "Replace battery"
        }
    },
    {
        "id": 21570,
        "level": 0,
        "en": {
            "description": "DI emergency brake",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 12851,
        "level": 0,
        "en": {
            "description": "Motor overload warning",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 12817,
        "level": 0,
        "en": {
            "description": "Brake resistor overload alarm",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 25385,
        "level": 0,
        "en": {
            "description": "External braking resistor too small",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 13105,
        "level": 0,
        "en": {
            "description": "Motor power cable disconnection",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 25386,
        "level": 0,
        "en": {
            "description": "Change of parameters requires re-powering to take effect",
            "cause": "The modified parameters are parameters that take effect after power off.",
            "solution": "Clear the alarm and power on again"
        }
    },
    {
        "id": 30208,
        "level": 0,
        "en": {
            "description": "Frequent parameter storage",
            "cause": "The host computer system repeatedly changes parameters",
            "solution": "Check whether the upper computer is working normal, or contact technical support engineer"
        }
    },
    {
        "id": 21571,
        "level": 0,
        "en": {
            "description": "Forward overtravel warning",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 21572,
        "level": 0,
        "en": {
            "description": "Reverse overtravel warning",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 29569,
        "level": 0,
        "en": {
            "description": "Internal failure of the encoder",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 12597,
        "level": 0,
        "en": {
            "description": "Input phase failure warning",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 65432,
        "level": 0,
        "en": {
            "description": "Zero return mode setting error",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 65344,
        "level": 0,
        "en": {
            "description": "Parameter recognition failure",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 21121,
        "level": 0,
        "en": {
            "description": "internal error",
            "cause": "watchdog reset",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 29956,
        "level": 0,
        "en": {
            "description": "FPGA configuration error",
            "cause": "FPGA initialization failed",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 51020,
        "level": 0,
        "en": {
            "description": "Driver board identification error",
            "cause": "PowerID error",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 29568,
        "level": 0,
        "en": {
            "description": "Encoder connection error",
            "cause": "1. Encoder plug is loose 2. Encoder type setting is wrong 3. Motor encoder is damaged 4. Driver failure",
            "solution": "Check the cable connection of encoder, or contact technical support engineer"
        }
    },
    {
        "id": 8992,
        "level": 0,
        "en": {
            "description": "Software overcurrent",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 9088,
        "level": 0,
        "en": {
            "description": "Current zero point too large",
            "cause": "Current sampling module bootstrap failed",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 30080,
        "level": 0,
        "en": {
            "description": "EtherCAT communication failure",
            "cause": "EtherCAT communication disconnected",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 33921,
        "level": 0,
        "en": {
            "description": "Excessive speed tracking error",
            "cause": "1. The motor is stalled 2. The UVW output is disconnected 3. Torque output is limited 4. The driver gain setting is too small 5. The driver or motor is damaged",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 21120,
        "level": 0,
        "en": {
            "description": "STO Warning",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 21569,
        "level": 0,
        "en": {
            "description": "Upper and lower board connection failure",
            "cause": "Abnormal connection between servo control board and drive board",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 8980,
        "level": 0,
        "en": {
            "description": "Busbar overcurrent",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 17169,
        "level": 0,
        "en": {
            "description": "Damaged or uninstalled temperature measuring resistors",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 29572,
        "level": 0,
        "en": {
            "description": "Encoder Eeprom reading CRC fault",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    },
    {
        "id": 12928,
        "level": 0,
        "en": {
            "description": "Servo and motor power matching faults",
            "cause": "",
            "solution": "System error, please contact technical support engineer"
        }
    }
]
