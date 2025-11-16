class Model:
    
    def fit(self, X, y):
        
        raise NotImplementedError("fit() must be implemented by subclasses.")

    def predict(self, X):
        
        raise NotImplementedError("predict() must be implemented by subclasses.")
