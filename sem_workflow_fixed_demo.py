#!/usr/bin/env python3
"""
SEM-Workflow Skill - 修复后的演示
展示：一个社会学研究者如何使用 sem-analyzer 完成真实分析

这个脚本演示了 bug 修复后的理想工作流程
"""

import sys
import importlib.util
from pathlib import Path

# ========== [设置] 加载 sem-workflow 模块 ==========
sem_workflow_dir = Path(r"C:\Users\zjian\.opencode\skills\sem-workflow")
sys.path.insert(0, str(sem_workflow_dir))

def load_module(name, filepath):
    spec = importlib.util.spec_from_file_location(name, filepath)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module

try:
    agent_mod = load_module('sem_workflow.agent', sem_workflow_dir / 'agent.py')
    SEMWorkflowAgent = agent_mod.SEMWorkflowAgent
except Exception as e:
    print(f"Failed to load: {e}")
    exit(1)

# ========== [模拟] 用户交互过程 ==========

def demo_interactive_session():
    """
    模拟：社会学研究者使用 sem-analyzer 的完整对话流程
    """

    print("="*80)
    print("SEM-WORKFLOW SKILL - DEMO SESSION (Fixed Version)")
    print("="*80)

    agent = SEMWorkflowAgent()

    # ---------- Step 1: 上传数据 ----------
    print("\n[SYSTEM] Ready to analyze your CSV data.")
    data_file = "test_sem_data.csv"
    print(f"[USER] I have a file: {data_file}")

    try:
        data, inspection = agent.load_data(data_file)
        print(f"\n[SYSTEM] Data loaded:")
        print(f"  - Sample size: {inspection['n_rows']}")
        print(f"  - Variables: {inspection['n_cols']}")
        print(f"  - Missing: {inspection['missing_total']} cells ({inspection['missing_percent']:.1f}%)")
    except Exception as e:
        print(f"[ERROR] {e}")
        return

    # ---------- Step 2: 缺失值分析 ----------
    missing = agent.assess_missing_data(data)
    print(f"\n[SYSTEM] Missing data analysis:")
    print(f"  - Complete cases: {missing['complete_cases']} ({missing['complete_percent']:.1f}%)")
    print(f"  - Recommendation: {missing['recommendation']}")

    # ---------- Step 3: 输入理论模型 ----------
    print("\n[SYSTEM] Please describe your theoretical model.")
    print("  I'll ask you a few questions to build the SEM specification.")

    # 模拟用户输入（实际应用中会通过 input() 获取）
    user_theory = {
        "latent_variables": {
            "job_satisfaction": ["sat1", "sat2", "sat3", "sat4"],
            "work_engagement": ["eng1", "eng2", "eng3", "eng4"],
            "organizational_loyalty": ["loy1", "loy2", "loy3", "loy4"]
        },
        "structural_paths": [
            {"outcome": "work_engagement", "predictors": ["job_satisfaction"]},
            {"outcome": "organizational_loyalty", "predictors": ["work_engagement", "job_satisfaction"]}
        ],
        "covariances": []
    }

    print("\n[USER] My theory:")
    print("  1. Latent constructs:")
    print("     - job_satisfaction (measured by sat1-sat4)")
    print("     - work_engagement (measured by eng1-eng4)")
    print("     - organizational_loyalty (measured by loy1-loy4)")
    print("  2. Structural paths:")
    print("     - work_engagement ~ job_satisfaction")
    print("     - organizational_loyalty ~ work_engagement + job_satisfaction")

    agent.theory = user_theory

    # ---------- Step 4: 理论验证 ----------
    print("\n[SYSTEM] Validating theory against data...")
    is_valid, issues = agent.validate_theory(user_theory, data)

    if not is_valid:
        print(f"[WARNING] Issues found:")
        for issue in issues:
            print(f"  - {issue}")
        print("[SYSTEM] Please revise your theory and try again.")
        return
    else:
        print("[SYSTEM] Theory looks good!")
        n_params = agent._count_parameters(user_theory)
        print(f"  - Parameters to estimate: {n_params}")
        print(f"  - N/parameters ratio: {len(data)/n_params:.1f}")

    # ---------- Step 5: 构建模型语法 ----------
    print("\n[SYSTEM] Building SEM model syntax...")
    model_desc = agent.build_model_description(user_theory)
    print("[SYSTEM] Model specification:")
    print("-"*50)
    print(model_desc)
    print("-"*50)

    # ---------- Step 6: 模型拟合 ----------
    print("\n[SYSTEM] Fitting model to data...")
    success, results = agent.fit_model(data, obj='MLW', solver='SLSQP')

    if not success:
        print("[ERROR] Model fitting failed!")
        print(f"Details: {results}")
        return
    else:
        print("[SYSTEM] Model fitted successfully!")
        print(f"  - Optimizer: {results['solver']}")
        print(f"  - Objective: {results['objective']}")
        print(f"  - Results: {str(results['results'])[:100]}...")

    # ---------- Step 7: 模型诊断（修复后的版本） ----------
    print("\n[SYSTEM] Calculating model fit indices...")
    fit_stats = agent.get_fit_indices()

    print("\n[SYSTEM] Fit statistics:")
    # 模拟修复后的输出格式
    for idx, row in fit_stats.iterrows():
        val = row.get('Value', row.iloc[0])
        print(f"  {idx}: {val:.4f}")

    fit_interp = agent.interpret_fit()
    print(f"\n[SYSTEM] Overall fit: {fit_interp['overall_fit']}")
    if fit_interp['issues']:
        print("  Concerns:")
        for issue in fit_interp['issues']:
            print(f"   - {issue}")

    # ---------- Step 8: 参数解释 ----------
    print("\n[SYSTEM] Interpreting parameter estimates...")
    params = agent.explain_parameters()

    if "measurement_model" in params:
        print("\n[SYSTEM] Measurement Model (Factor Loadings):")
        for indicator, loadings in params["measurement_model"].items():
            # 只显示显著的载荷
            for loading in loadings:
                if loading['significant']:
                    std_load = loading.get('std_estimate', loading['estimate'])
                    sig_marker = "*" if loading['significant'] else ""
                    print(f"  {loading['indicator']} -> {loading['factor']}: "
                          f"{loading['estimate']:.3f} "
                          f"(p={loading['p_value']:.4f}){sig_marker}")

    if "structural_model" in params:
        print("\n[SYSTEM] Structural Model (Path Coefficients):")
        for outcome, paths in params["structural_model"].items():
            for path in paths:
                sig_marker = "*" if path['significant'] else ""
                print(f"  {path['from']} -> {path['to']}: "
                      f"β = {path['estimate']:.3f} "
                      f"(p={path['p_value']:.4f}) "
                      f"[{path['effect_size']} effect]{sig_marker}")

    if params["problematic"]:
        print("\n[WARNING] Problematic parameters detected:")
        for p in params["problematic"][:5]:
            print(f"  - {p}")

    # ---------- Step 9: 生成报告 ----------
    print("\n[SYSTEM] Generating analysis report...")
    report = agent.generate_report("sem_analysis_report.txt")
    print("[SYSTEM] Report saved to: sem_analysis_report.txt")

    print("\n" + "="*80)
    print("ANALYSIS COMPLETE")
    print("="*80)
    print("\nNext steps you might want:")
    print("  1. Export parameter estimates to CSV for your paper")
    print("  2. Generate a path diagram for presentation")
    print("  3. Run a multi-group analysis if you have groups")
    print("  4. Calculate indirect effects if you have mediators")

if __name__ == "__main__":
    demo_interactive_session()
