# -*- coding: utf-8 -*-
"""
禄命法八字排盘 API
运行方式: python server.py
接口: POST /api/calculate
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import sys
import os

algo_path = os.path.join(os.path.dirname(__file__), '..', '..', '算法')
sys.path.insert(0, os.path.abspath(algo_path))

from 八字排盘算法 import calculate_bazi
from 流年算法 import get_current_liunian, get_liunian, get_year_months, get_month_days
from 大运小运算法 import calculate_dayun_xiaoyun

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    return '''
    <!DOCTYPE html>
    <html>
    <head><title>禄命排盘API</title></head>
    <body style="font-family: Arial; padding: 20px; background: #1A1A1A; color: #fff;">
        <h1 style="color: #D4AF37;">禄命法八字排盘 API</h1>
        <p>API 端点: POST /api/calculate</p>
        <pre style="background: #252525; padding: 15px; border-radius: 8px;">
请求示例:
{
    "name": "张三",
    "gender": "male",
    "date_type": "solar",
    "solar_year": 2006,
    "solar_month": 1,
    "solar_day": 1,
    "hour": 12,
    "minute": 30,
    "longitude": 120,
    "use_true_solar": true
}
        </pre>
    </body>
    </html>
    '''

@app.route('/api/calculate', methods=['POST'])
def calculate():
    try:
        data = request.get_json()
        
        name = data.get('name', '匿名')
        gender = data.get('gender', 'male')
        date_type = data.get('date_type', 'solar')
        hour = data.get('hour', 12)
        minute = data.get('minute', 0)
        longitude = data.get('longitude', 120)
        use_true_solar = data.get('use_true_solar', True)
        
        if date_type == 'solar':
            year = data.get('solar_year')
            month = data.get('solar_month')
            day = data.get('solar_day')
            
            if not all([year, month, day]):
                return jsonify({'error': '缺少公历日期参数'}), 400
            
            result = calculate_bazi(year, month, day, hour, minute,
                                   is_lunar=False,
                                   longitude=longitude,
                                   use_true_solar=use_true_solar)
        else:
            year = data.get('lunar_year')
            month = data.get('lunar_month')
            day = data.get('lunar_day')
            is_leap_month = data.get('is_leap_month', False)
            
            if not all([year, month, day]):
                return jsonify({'error': '缺少农历日期参数'}), 400
            
            result = calculate_bazi(year, month, day, hour, minute,
                                   is_lunar=True,
                                   is_leap_month=is_leap_month,
                                   longitude=longitude,
                                   use_true_solar=use_true_solar)
        
        result['name'] = name
        result['gender'] = gender
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/liunian', methods=['GET'])
def liunian_get():
    """获取当前流年流月流日"""
    try:
        result = get_current_liunian()
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/liunian', methods=['POST'])
def liunian_query():
    """查询任意时间的流年流月流日"""
    try:
        data = request.get_json()
        year = data.get('year')
        month = data.get('month', 1)
        day = data.get('day', 1)
        
        if not year:
            return jsonify({'error': '缺少年份参数'}), 400
        
        result = get_liunian(year, month, day)
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/liunian/year', methods=['POST'])
def liunian_year():
    """获取某年12个月的干支列表"""
    try:
        data = request.get_json()
        year = data.get('year')
        
        if not year:
            return jsonify({'error': '缺少年份参数'}), 400
        
        result = get_year_months(year)
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/liunian/month', methods=['POST'])
def liunian_month():
    """获取某年某月所有日期的干支列表"""
    try:
        data = request.get_json()
        year = data.get('year')
        month = data.get('month')
        
        if not year or not month:
            return jsonify({'error': '缺少年份或月份参数'}), 400
        
        result = get_month_days(year, month)
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/dayun', methods=['POST'])
def dayun_calculate():
    """计算大运小运"""
    try:
        data = request.get_json()
        
        bazi_result = data.get('bazi_result')
        gender = data.get('gender', 'male')
        birth_year = data.get('birth_year')
        birth_month = data.get('birth_month')
        birth_day = data.get('birth_day')
        birth_hour = data.get('birth_hour', 12)
        birth_minute = data.get('birth_minute', 0)
        
        if not bazi_result:
            return jsonify({'error': '缺少八字结果参数'}), 400
        if not birth_year or not birth_month or not birth_day:
            return jsonify({'error': '缺少出生日期参数'}), 400
        
        result = calculate_dayun_xiaoyun(
            bazi_result, gender,
            birth_year, birth_month, birth_day,
            birth_hour, birth_minute
        )
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    print('=' * 50)
    print('禄命排盘 API 已启动')
    print('访问地址: http://localhost:5000')
    print('=' * 50)
    app.run(host='0.0.0.0', port=5000, debug=True)