# -*- coding: utf-8 -*-
"""
Created on Mon Aug 18 11:20:45 2025

@author: USER
"""

x = float(input("輸入體重(公斤): "))
y = float(input("輸入身高(公分): "))
print(f"BMI值 = {(x/(y/100)**2):.2f}")