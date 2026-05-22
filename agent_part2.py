    def interactive_workflow(self, filepath: str):
        """
        Run the complete interactive workflow with a user.

        This is the main entry point for interacting with researchers.
        """
        print("\n" + "=" * 80)
        print("SEM WORKFLOW AGENT")
        print("=" * 80)
        print("\nThis agent will guide you through structural equation modeling")
        print("using the semopy package in Python.\n")

        # Step 1: Load data
        print("Step 1: Loading data...")
        data, inspection = self.load_data(filepath)

        print(f"\nData loaded successfully!")
        print(f"  Rows: {inspection['n_rows']}")
        print(f"  Columns: {inspection['n_cols']}")
        print(
            f"  Missing data: {inspection['missing_total']} cells ({inspection['missing_percent']:.1f}%)"
        )

        # Step 2: Assess missing data
        print("\nStep 2: Assessing missing data...")
        missing_analysis = self.assess_missing_data(data)

        print(f"\nMissing data analysis:")
        print(
            f"  Complete cases: {missing_analysis['complete_cases']} ({missing_analysis['complete_percent']:.1f}%)"
        )
        print(f"  Recommendation: {missing_analysis['recommendation']}")

        # Step 3: Get theory
        print("\nStep 3: Specifying theoretical model...")
        print("\nPlease provide your theoretical model:")
        print("1. What are your latent variables (constructs)?")
        print("2. Which observed variables (indicators) measure each construct?")
        print("3. Are there any structural relationships between constructs?")
        print("4. Any correlations you expect between indicators or factors?\n")

        # In interactive mode, we would ask questions here
        # For now, we'll use a placeholder
        print("\nFor this demo, we'll use a simple example theory.")
        self.theory = {
            "latent_variables": {
                "factor1": ["x1", "x2", "x3"],
                "factor2": ["y1", "y2", "y3"],
            },
            "structural_paths": [{"outcome": "factor2", "predictors": ["factor1"]}],
            "covariances": [],
        }

        print("\nTheoretical model specified:")
        print("  factor1 =~ x1 + x2 + x3")
        print("  factor2 =~ y1 + y2 + y3")
        print("  factor2 ~ factor1\n")

        # Step 4: Validate theory
        print("Step 4: Validating theory against data...")
        is_valid, issues = self.validate_theory(self.theory, data)

        if not is_valid:
            print("\n⚠️  Issues found:")
            for issue in issues:
                print(f"  - {issue}")
            print("\nPlease address these issues before proceeding.\n")
            return False

        print("\n✓ Theory is valid for this data.\n")

        # Step 5: Build model
        print("Step 5: Building SEM model...")
        self.build_model_description(self.theory)
        print("Model description created:")
        print("-" * 40)
        print(self.model_desc)
        print("-" * 40)

        # Step 6: Fit model
        print("\nStep 6: Fitting model to data...")
        success, results = self.fit_model(data)

        if not success:
            print("\n❌ Model fitting failed!")
            print(f"Results: {results['results']}")
            print("\nTry:")
            print("  1. Checking for multicollinearity")
            print("  2. Simplifying the model")
            print("  3. Trying different optimization settings")
            return False

        print("\n✓ Model fitted successfully!")
        print(f"  Optimizer: {results['solver']}")
        print(f"  Objective: {results['objective']}")
        print(f"  Results: {results['results']}")

        # Step 7: Diagnostics
        print("\nStep 7: Assessing model fit...")
        self.get_fit_indices()

        fit_interp = self.interpret_fit()
        print(f"\nOverall fit: {fit_interp['overall_fit']}")
        print(f"  RMSEA: {self.fit_stats.get('RMSEA', 'N/A'):.3f}")
        print(f"  CFI: {self.fit_stats.get('CFI', 'N/A'):.3f}")
        print(f"  TLI: {self.fit_stats.get('TLI', 'N/A'):.3f}")
        print(f"  SRMR: {self.fit_stats.get('SRMR', 'N/A'):.3f}")

        if fit_interp["issues"]:
            print("\n⚠️  Fit concerns:")
            for issue in fit_interp["issues"]:
                print(f"  - {issue}")

        # Step 8: Interpret results
        print("\nStep 8: Interpreting parameter estimates...")
        param_exp = self.explain_parameters()

        print("\nStructural paths:")
        if "structural_model" in param_exp:
            for outcome, paths in param_exp["structural_model"].items():
                for path in paths:
                    sig_marker = "✓" if path["significant"] else "✗"
                    print(
                        f"  {path['from']} → {path['to']}: "
                        f"{path['estimate']:.4f} (p={path['p_value']:.4f}, "
                        f"{path['effect_size']}) {sig_marker}"
                    )

        print("\nMeasurement model (significant loadings only):")
        if "measurement_model" in param_exp:
            for latent, loadings in param_exp["measurement_model"].items():
                sig_loadings = [l for l in loadings if l["significant"]]
                if sig_loadings:
                    print(f"\n  {latent}:")
                    for loading in sig_loadings:
                        print(
                            f"    {loading['indicator']}: {loading['estimate']:.4f} (p={loading['p_value']:.4f})"
                        )

        # Step 9: Generate report
        print("\nStep 9: Generating report...")
        report = self.generate_report("sem_analysis_report.txt")

        print("\n✓ Analysis complete!")
        print("\nReport saved to: sem_analysis_report.txt")
        print("\n" + "=" * 80)

        return True


def main():
    """Demo of the SEM workflow agent."""
    # This would be called with actual user data
    print("SEM Workflow Agent Demo")
    print("This demo shows how the agent would work with user data.")
    print("\nTo use with your data:")
    print("  agent = SEMWorkflowAgent()")
    print("  agent.interactive_workflow('your_data.csv')")

    # Create a sample dataset for demo
    import numpy as np

    np.random.seed(42)

    n = 200
    data = pd.DataFrame(
        {
            "x1": np.random.normal(0, 1, n),
            "x2": np.random.normal(0, 1, n),
            "x3": np.random.normal(0, 1, n),
            "y1": np.random.normal(0, 1, n),
            "y2": np.random.normal(0, 1, n),
            "y3": np.random.normal(0, 1, n),
        }
    )

    # Add some structure
    data["x1"] = data["x1"] + 0.5 * np.random.normal(0, 1, n)
    data["x2"] = data["x2"] + 0.6 * np.random.normal(0, 1, n)
    data["y1"] = data["y1"] + 0.7 * np.random.normal(0, 1, n)

    # Save for demo
    data.to_csv("demo_data.csv", index=False)
    print("\nDemo dataset saved to: demo_data.csv")
    print("You can run: agent.interactive_workflow('demo_data.csv')")


if __name__ == "__main__":
    main()
