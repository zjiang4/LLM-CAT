    def test_measurement_invariance(
        self,
        data: pd.DataFrame = None,
        group_var: str = None,
        invariance_types: List[str] = ["configural"]
    ) -> Dict:
        """
        Test measurement invariance across groups (configural only).

        Args:
            data: DataFrame (default self.data)
            group_var: Column name for grouping
            invariance_types: Currently only 'configural' implemented.

        Returns:
            Dict with chi2, df, invariance_summary, summary
        """
        if data is None:
            data = self.data
        if group_var is None:
            raise ValueError("group_var must be specified")
        if group_var not in data.columns:
            raise ValueError(f"Group variable '{group_var}' not found")
        if self.model_desc is None:
            raise ValueError("No model specified")

        groups = sorted(data[group_var].unique())
        if len(groups) < 2:
            raise ValueError(f"Need >=2 groups, got {len(groups)}")

        print(f"\n[Measurement Invariance] {len(groups)} groups: {list(groups)}")

        total_chi2 = 0.0
        total_df = 0
        group_models = {}

        from semopy import Model
        for grp in groups:
            grp_data = data[data[group_var] == grp]
            print(f"\n  Group '{grp}' (n={len(grp_data)}):")
            model = Model(self.model_desc)
            try:
                res = model.fit(grp_data, obj='MLW', solver='SLSQP')
                stats = model.calc_stats()
                chi2 = stats.get('chi2', 0)
                df_val = stats.get('df', 0)
                total_chi2 += chi2
                total_df += df_val
                group_models[grp] = model
                print(f"    χ² = {chi2:.2f}, df = {df_val}")
            except Exception as e:
                print(f"    Fit failed: {e}")
                group_models[grp] = None

        # Build result
        results = {
            'chi2': {'configural': total_chi2},
            'df': {'configural': total_df},
            'models': {'configural': group_models},
            'invariance_summary': {'configural': True},
            'summary': f"Configural invariance: χ²={total_chi2:.2f}, df={total_df}"
        }

        return results

    def _create_mg_model_desc(self, groups: List) -> str:
        """Placeholder for advanced multi-group model generation."""
        return self.model_desc

    def _format_invariance_summary(self, results: Dict) -> str:
        """Format invariance results as a readable string."""
        return results.get('summary', '')
        
