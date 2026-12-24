import logging
import os
from time import sleep
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

#准备参数化数据
data = [('practice', 'SuperSecretPassword!','You logged into a secure area!'),
        ('practice', '1234567','Your password is invalid!'),
        ('666666', '123456','Your username is invalid!')]
class TestCase:
    #方法级别的初始化方法
    def setup_method(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)
        # 相对路径，相对于当前 py 文件
        rel_path = "local_login.html"
        abs_html = os.path.abspath(os.path.join(os.path.dirname(__file__), rel_path))
        url = "file:///" + abs_html.replace("\\", "/")
        self.driver.get(url)
    #方法级别的卸载方法
    def teardown_method(self):
        sleep(1)
        self.driver.quit()
    #参数化测试方法
    @pytest.mark.parametrize("username, password, expect",data)
    def test_login(self, username, password, expect):
        # 输入用户名
        self.driver.find_element_by_name("username").send_keys(username)
        # 输入密码
        self.driver.find_element_by_name("password").send_keys(password)
        # 点击登录
        self.driver.find_element_by_id("submit-login").click()
        # 获取登录后提示信息
        information_tip = self.driver.find_element(By.CSS_SELECTOR, "#flash > b").text
        assert expect == information_tip

    #正确用户名、密码、验证码登录，增加注解跳过该测试方法
    @pytest.mark.skip(reason="跳过")
    def test_nomal_login(self):
        # 输入用户名
        self.driver.find_element_by_name("username").send_keys("practice")
        # 输入密码
        self.driver.find_element_by_name("password").send_keys("SuperSecretPassword!")
        # 点击登录
        self.driver.find_element_by_id("submit-login").click()
        # 获取登录后提示信息
        information_tip = self.driver.find_element(By.CSS_SELECTOR, "#flash > b").text
        assert "You logged into a secure area!" == information_tip