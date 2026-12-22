if __name__=="__main__":
    from PDF_dir_RAG_main import ask_rag
    from eval_set import eval_set

    passed=0
    for item in eval_set:
        question=item["question"]
        keywords=item["expected_keywords"]
        expected_source=item["expected_source"]

        answer,sources=ask_rag(question)
        print("\n"+"=="*30)
        print(f"\n问题:{question}")
        print(f"回答:{answer}")
        print("\n"+"-"*50)
        print(f"来源列表:{sources}")

        answer_clean=answer.replace(" ","")
        if expected_source is None:
            #防幻觉题：出现“不知道”或“未提及”任一即可
            kw_ok=any(kw in answer_clean for kw in keywords)
            src_ok=True
        else:
            #普通题：所欲关键词都必须出现
            kw_ok=all(kw in answer_clean for kw in keywords)
            src_ok=any(expected_source in s for s in sources)

        if kw_ok and src_ok:
            passed+=1
            print("结果:通过")
        else:
            print(f"结果:不通过|关键词对:{kw_ok}|来源对:{src_ok}")

    print(f"\n总通过:{passed}/{len(eval_set)}")