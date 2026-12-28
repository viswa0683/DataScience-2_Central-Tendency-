class Class_func_quan_qual():
    
    def quanQual(dataset):
        l_quantitative = [] # Empty list 
        l_qualitative = []
    
        for l_columnname in dataset.columns:
            if dataset[l_columnname].dtype == 'str':
                l_quantitative.append(l_columnname)
            else:
                l_qualitative.append(l_columnname)
    
        return l_quantitative, l_qualitative
