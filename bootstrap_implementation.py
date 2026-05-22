    def bootstrap_confidence_intervals(
        self,
        data: pd.DataFrame = None,
        n_bootstrap: int = 1000,
        alpha: float = 0.05,
        random_state: int = 42
    ) -> pd.DataFrame:
        """
        Calculate bootstrap confidence intervals for parameter estimates.
        
        Uses non-parametric bootstrap (resampling rows with replacement).
        
        Args:
            data: DataFrame to use (defaults to self.data)
            n_bootstrap: Number of bootstrap samples (default 1000)
            alpha: Significance level for CI (default 0.05 for 95% CI)
            random_state: Random seed for reproducibility
            
        Returns:
            DataFrame with columns:
            - parameter (e.g., 'sat1 ~ job_satisfaction')
            - estimate (original)
            - bootstrap_mean
            - bootstrap_std_error
            - ci_lower (percentile method)
            - ci_upper (percentile method)
            - bootstrap_samples (list of estimates for each sample)
        
        Note: This can be time-consuming. For 1000 bootstrap samples,
        it fits the model 1000 times.
        """
        if data is None:
            data = self.data
        if self.model_desc is None:
            raise ValueError("No model specified. Build model description first.")
        if self.parameter_estimates is None:
            raise ValueError("Model not fitted yet. Run fit_model() first.")
        
        np.random.seed(random_state)
        
        # Store original estimates with parameter names
        original_params = {}
        for idx, row in self.parameter_estimates.iterrows():
            param_name = f"{row['lval']} {row['op']} {row['rval']}"
            original_params[param_name] = self._to_float(row["Estimate"])
        
        # Collect bootstrap estimates
        bootstrap_estimates = {param: [] for param in original_params.keys()}
        
        try:
            from semopy import Model
        except ImportError:
            raise ImportError("semopy is required for bootstrap")
        
        print(f"\n[Bootstrap] Starting {n_bootstrap} bootstrap samples...")
        print("  This may take a while. Progress: ", end="", flush=True)
        
        for i in range(n_bootstrap):
            # Sample with replacement
            boot_data = data.sample(frac=1.0, replace=True, random_state=random_state+i)
            
            try:
                model = Model(self.model_desc)
                results = model.fit(boot_data, obj='MLW', solver='SLSQP')
                if results is not None:
                    boot_params = model.inspect()
                    for idx, row in boot_params.iterrows():
                        param_name = f"{row['lval']} {row['op']} {row['rval']}"
                        if param_name in bootstrap_estimates:
                            estimate = self._to_float(row["Estimate"])
                            bootstrap_estimates[param_name].append(estimate)
            except Exception:
                # Silently skip failed bootstrap iterations
                continue
            
            # Progress indicator every 100 iterations
            if (i + 1) % 100 == 0:
                print(f"{i+1}/{n_bootstrap}...", end="", flush=True)
        
        print(" Done!")
        
        # Build results DataFrame
        results_list = []
        ci_lower = alpha / 2 * 100
        ci_upper = (1 - alpha / 2) * 100
        
        for param, original in original_params.items():
            boot_vals = bootstrap_estimates[param]
            if len(boot_vals) > 0:
                mean_val = np.mean(boot_vals)
                std_val = np.std(boot_vals, ddof=1)
                ci_low = np.percentile(boot_vals, ci_lower)
                ci_high = np.percentile(boot_vals, ci_upper)
                success_rate = len(boot_vals) / n_bootstrap * 100
            else:
                mean_val = np.nan
                std_val = np.nan
                ci_low = np.nan
                ci_high = np.nan
                success_rate = 0.0
            
            results_list.append({
                'parameter': param,
                'estimate': original,
                'bootstrap_mean': mean_val,
                'bootstrap_std_error': std_val,
                'ci_lower': ci_low,
                'ci_upper': ci_high,
                'bootstrap_samples': len(boot_vals),
                'bootstrap_success_rate': success_rate
            })
        
        results_df = pd.DataFrame(results_list)
        self.bootstrap_results = results_df
        
        return results_df
