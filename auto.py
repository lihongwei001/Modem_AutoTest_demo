import time
from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy

#配置appium参数

from selenium.webdriver.support.ui import WebDriverWait
desired_caps = {
    "platformName": "Android",  # 平台名称，这里是 Android
    "platformVersion": "14",  # Android 系统版本号，根据实际情况修改
    "deviceName": "cd390574",  # 设备名称，可以是任意字符串，用于标识设备
    "appPackage": "com.mipay.wallet",  # 要打开的应用的包名
    "appActivity": "com.xiaomi.jr.app.MiFinanceActivity",  # 要打开的应用的主 Activity
    'automationName': 'UiAutomator2',  # 使用的自动化引擎
    "noReset": True  # 不重置应用状态
 }

driver = webdriver.Remote("http://127.0.0.1:4723/", desired_caps)

try:
    time.sleep(10)
except Exception as e:
    print(e)
finally:
    driver.quit()

import time
from appium.options.common.base import AppiumOptions

def create_driver():
    """
    AppiumOptions():
        用于配置 Appium 测试的通用选项，可用于 Android 和 iOS 平台
        可以设置通用的测试选项，如平台名称、版本、自动化引擎等
    """
    # 创建 AppiumOptions 对象
    options = AppiumOptions()
    # 加载测试的配置选项和参数(Capabilities配置)
    options.load_capabilities({
        # 自动化测试的引擎
        "automationName": "uiautomator2",
        # 平台名称
        "platformName": "Android",
        # 系统版本
        "platformVersion": "14",
        # 设备的名称
        "deviceName": "cd390574",
        # 待测试应用的包名
        "appPackage": "com.mipay.wallet",
        # 待测试应用的活动（Activity）名称
        "appActivity": "com.xiaomi.jr.app.MiFinanceActivity",
        # 设置使用 Unicode 编码方式发送字符串到设备的键盘
        "unicodeKeyboard": "true",
        # 设置重置设备的软键盘状态并隐藏键盘
        "restKeyboard": "true"
    })

    # Appium服务器地址端口，本地用http://127.0.0.1:4723
    appium_host = 'http://127.0.0.1:4723'

    return webdriver.Remote(appium_host, options=options)
if __name__ == "__main__":
    driver = create_driver()
    time.sleep(30)
