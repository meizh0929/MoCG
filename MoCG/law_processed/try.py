import pickle as pk

law_file_order = pk.load(open('../law_processed/law_label2index_big.pkl', 'rb'))
print(len(law_file_order))