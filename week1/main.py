import pandas as pd
import numpy as np
import matplotlib
import sklearn
import os

def load_data():
    print("="*12,"load_data" + "="*12)
    if(os.path.exists('C:/GroundWork/student-habits-project/data/student_habits.csv')):
        df = pd.read_csv('C:/GroundWork/student-habits-project/data/student_habits.csv',encoding="utf-8-sig")
        x,y = df.shape
        print(f"데이터 로드 완료: {x}행 x {y}열")
        return df
    else:
        print("파일이 존재하지 않습니다, 프로그램을 종료합니다.")
        return


def explore_structure(df):
    print("="*12,"explore_structure","="*12)
    x,y = df.shape
    print("----------전체 행수와 열수----------")
    print(f"{x}행 {y}열")
    print("----------각 컬럼의 이름과 자료형----------")
    print(df.dtypes)
    print("----------상위 5행----------")
    print(df.head(5))

def show_statistics(df):
    print("="*12,"show_statistics","="*12)
    print(df.describe())
    # count: 결측치를 제외한 데이터 수
    # mean: 평균값
    # std: 표준편차
    # min,max: 최소값,최댓값
    # 25%,50%,75%: 하위25%, 중앙값, 하위75% 기준값(사분위수)
    for col in df.select_dtypes(include='number'):
        print(f"[{col}]: {df[col].mean()}")

def check_missing(df):
    print("="*12,"check_missing","="*12)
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
            # percent를 그냥 출력하면 np.float64(비율) 이렇게 나왔는데
            # .item()쓰면 기본 데이터타입으로 바뀐다해서 써봤다. 잘 된다.
            # .item()이 배열의 요소를 파이썬 표준 기본형 데이터로 변환할때 사용된다고 한다.
            dic[col] = [percent.item(),severity]
        elif percent >=5 and percent < 20:
            severity = "주의"
            dic[col] = [percent.item(),severity]
        elif percent >= 20:
            severity = "높음"
            dic[col] = [percent.item(),severity]
    print(dic)

def numpy_stats(df):
    print("="*12,"numpy_stats","="*12)
    for col in df.select_dtypes(include = 'number'):
        nparr = df[col].dropna().values
        print(f"----------{col}----------")
        np_mean = np.mean(nparr)
        np_std = np.std(nparr,ddof=1)
        np_median = np.median(nparr)
        np_minimum = np.min(nparr)
        np_maximum = np.max(nparr)
        if col == 'study_hours':
            study_arr = df[col].dropna().values
            study_arr = study_arr[study_arr>=6]
            print(f"6시간 이상 공부하는 학생 수: {len(study_arr)}") 
        col_desc = df[col].describe()
        df_mean = col_desc['mean']
        df_std = col_desc['std']
        df_median = col_desc['50%']
        df_minimum = col_desc['min']
        df_maximum = col_desc['max']

        # np_mean == df_mean으로 쓰면 소수점 15번째 자리가 차이가 나서
        # numpy의 isclose를 쓰면 오차범위 이내면 True를 반환한다고 해서 사용했다.
        # numpy.isclose(a, b, rtol=1e-05, atol=1e-08, equal_nan=False)
        # rtol이 상대오차고 atol이 절대오차
        # absolute(a - b) <= (atol + rtol * absolute(b)) 라고한다.
        if np.isclose(np_mean, df_mean):
            print(f"[{col}] numpy 평균: {np_mean}, pandas 평균:{df_mean}, 평균 일치")
        else:
            print(f"[{col}] numpy 평균: {np_mean}, pandas 평균:{df_mean}, 평균 불일치")        

        if np_std == df_std:
            print(f"[{col}] numpy 표준편차: {np_std}, pandas 표준편차:{df_std}, 표준편차 일치")
        else:
            print(f"[{col}] numpy 표준편차: {np_std}, pandas 표준편차:{df_std}, 표준편차 불일치")

        if np_median == df_median:
            print(f"[{col}] numpy 중앙값: {np_median}, pandas 중앙값:{df_median}, 중앙값 일치")
        else:
            print(f"[{col}] numpy 중앙값: {np_median}, pandas 중앙값:{df_median}, 중앙값 불일치")

        if np_minimum == df_minimum:
            print(f"[{col}] numpy 최소값: {np_minimum}, pandas 최소값:{df_minimum}, 최소값 일치")
        else:
            print(f"[{col}] numpy 최소값: {np_minimum}, pandas 최소값:{df_minimum}, 최소값 불일치")
        
        if np_maximum == df_maximum:
            print(f"[{col}] numpy 최소값: {np_maximum}, pandas 최소값:{df_maximum}, 최댓값 일치")
        else:
            print(f"[{col}] numpy 최소값: {np_maximum}, pandas 최소값:{df_maximum}, 최댓값 불일치")

def main():
    df = load_data()
    explore_structure(df)
    show_statistics(df)
    check_missing(df)
    numpy_stats(df)

if __name__ == '__main__':
    main()        