import pandas as pd
import numpy as np
import matplotlib
import sklearn
import os

def load_data():
    if(os.path.exists('C:/GroundWork/student-habits-project/data/student_habits.csv')):
        df = pd.read_csv('C:/GroundWork/student-habits-project/data/student_habits.csv',encoding="utf-8-sig")
        x,y = df.shape
        print(f"데이터 로드 완료: {x}행 x {y}열")
        return df
    else:
        print("파일이 존재하지 않습니다, 프로그램을 종료합니다.")
        return


def explore_structure(df):
    x,y = df.shape
    print("----------전체 행수와 열수----------")
    print(f"{x}행 {y}열")
    print("----------각 컬럼의 이름과 자료형----------")
    print(df.dtypes)
    print("----------상위 5행----------")
    print(df.head(5))

def show_statistics(df):
    print(df.describe())
    # count: 결측치를 제외한 데이터 수
    # mean: 평균값
    # std: 표준편차
    # min,max: 최소값,최댓값
    # 25%,50%,75%: 하위25%, 중앙값, 하위75% 기준값(사분위수)
    for col in df.select_dtypes(include='number'):
        print(df[col].mean())

def check_missing(df):
    dic = {}
    missing_values = df.isnull().sum()
    # pandas는 boolean indexing이 가능하다고 함
    # 인덱스에 불리언 값을 넣으면 시리즈별로 True/False가 나오는데
    # 그러면 그 True/False 값에 맞춰 시리즈가 자동으로 인덱싱된다.
    result = missing_values[missing_values>=1]
    for col in result.index:
        percent = df[col].isnull().sum() / len(df) *100
        if percent < 5:
            severity = "낮음"
            dic[col] = severity
        elif percent >=5 and percent < 20:
            severity = "주의"
            dic[col] = severity
        elif percent >= 20:
            severity = "높음"
            dic[col] = severity
    print(dic)

def main():
    df = load_data()
    #explore_structure(df)
    #show_statistics(df)
    check_missing(df)

if __name__ == '__main__':
    main()        