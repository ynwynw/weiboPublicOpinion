from spiderContent import start as contentStart
from spiderComments import start as commentsStart
import os
from sqlalchemy import create_engine
import pandas as pd
import sys
import io
engine = create_engine('mysql+pymysql://root:root@127.0.0.1/weiboPublicOpinion?charset=utf8mb4')

def save_to_sql():
    try:
        articleOldPd = pd.read_sql('select * from article', engine)
        articleNewPd = pd.read_csv('./articleData.csv')
        concatPd = pd.concat([articleNewPd,articleOldPd],join='inner')
        concatPd = concatPd.drop_duplicates(subset='id', keep='last')
        concatPd.to_sql('article',con=engine, if_exists='replace',index=False)

        commentOldPd = pd.read_sql('select * from comments', engine)
        commentNewPd = pd.read_csv('./commentsData.csv')
        concatCommentPd = pd.concat([commentNewPd, commentOldPd], join='inner')
        concatCommentPd = concatCommentPd.drop_duplicates(subset='content', keep='last')
        concatCommentPd.to_sql('comments',con=engine, if_exists='replace',index=False)
    except:
        articleNewPd = pd.read_csv('./articleData.csv')
        commentNewPd = pd.read_csv('./commentsData.csv')
        articleNewPd.to_sql('article', con=engine, if_exists='replace',index=False)
        commentNewPd.to_sql('comments', con=engine, if_exists='replace',index=False)

    os.remove('./articleData.csv')
    os.remove('./commentsData.csv')



def main():
    print('正在爬取文章内容...')
    contentStart(2,2)
    print('正在爬取评论内容...')
    commentsStart()
    print('爬取完毕正在存储中...')
    save_to_sql()

def fix_encoding():
    # 获取控制台当前编码（如Windows默认GBK，Linux/macOS默认UTF-8）
    console_encoding = sys.stdout.encoding or 'utf-8'
    try:
        # 重新包装标准输出，指定编码为控制台编码
        sys.stdout = io.TextIOWrapper(
            sys.stdout.buffer,
            encoding=console_encoding,
            errors='replace'  # 无法编码的字符用�替代，避免崩溃
        )
        # 同样修复标准错误输出（错误信息通常通过stderr打印）
        sys.stderr = io.TextIOWrapper(
            sys.stderr.buffer,
            encoding=console_encoding,
            errors='replace'
        )
    except Exception as e:
        print(f"编码修复失败: {e}")
if __name__ == '__main__':
    fix_encoding()
    main()
