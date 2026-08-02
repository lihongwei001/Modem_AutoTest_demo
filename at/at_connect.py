import serial
import time

# -------------------------- 配置参数（重点修改！） --------------------------
# 串口端口号：Windows填COM3/COM4等，Linux/Mac填/dev/ttyUSB0
PORT = "COM3"
# 波特率：模块常见9600或115200，根据你的模块修改
BAUDRATE = 115200

# 1. 打开串口
try:
    # 初始化串口，设置基本参数
    ser = serial.Serial(
        port=PORT,
        baudrate=BAUDRATE,
        bytesize=8,  # 8位数据位
        parity='N',  # 无校验位
        stopbits=1,  # 1位停止位
        timeout=3  # 读取超时3秒
    )
    print(f"✅ 串口 {PORT} 打开成功")
except Exception as e:
    print(f"❌ 串口打开失败：{e}")
    exit()  # 串口打开失败直接退出

# 2. 发送AT指令
try:
    # 清空缓冲区，避免残留数据
    ser.flushInput()
    ser.flushOutput()

    # 发送AT指令（加\r是AT指令的标准结尾）
    cmd = "AT\r"
    ser.write(cmd.encode('utf-8'))
    print(f"📤 已发送指令：AT")

    # 等待模块响应（0.5秒足够，模块响应很快）
    time.sleep(0.5)

    # 读取返回的所有数据
    if ser.in_waiting > 0:
        response = ser.read(ser.in_waiting).decode('utf-8', errors='ignore')
        print(f"📥 模块返回值：\n{response}")
    else:
        print("❌ 未收到模块响应")

except Exception as e:
    print(f"❌ 指令发送失败：{e}")

# 3. 关闭串口
finally:
    ser.close()
    print("🔌 串口已关闭")