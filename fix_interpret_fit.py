import sys

# Read file
with open("C:\Users\zjian\.opencode\skills\sem-workflow\agent.py", "r") as f:
    lines = f.readlines()

# Fix lines around 311-318
# Find the block starting with chi2 = self._to_float(stats.get(
# Replace with original logic without _to_float

fixed_lines = []
i = 0
while i < len(lines):
    line = lines[i]
    # Look for the problematic block
    if 'chi2 = self._to_float(stats.get(' in line:
        # Replace with original: collect the argument, close parenthesis properly
        # Original: chi2 = stats.get("chi2", stats.at[0, "chi2"] if "chi2" in stats.index else None)
        fixed_lines.append('            chi2 = stats.get(\n')
        i += 1
        # Continue until closing parenthesis? Actually easier to manually reconstruct.
        # Skip lines until we find the line with ) after get(, but include the arguments
        inner_lines = []
        paren_count = 1  # already saw '('
        while i < len(lines) and paren_count > 0:
            l = lines[i]
            paren_count += l.count('(') - l.count(')')
            inner_lines.append(l)
            i += 1
            if paren_count == 0:
                break
        # inner_lines now contains the argument lines, the last one has closing paren)
        # Reconstruct: chi2 = stats.get( *inner_lines_without_last_paren )
        # Actually inner_lines includes the final ')' line; we'll reconstruct differently
        # Simpler: just replace the whole block with a known good version
        i = max(0, i-3)  # back up a bit to redo
        fixed_lines.append('            chi2 = stats.get("chi2", stats.at[0, "chi2"] if "chi2" in stats.index else None)\n')
        # Skip p-value search
        while i < len(lines) and not lines[i].strip().startswith('if chi2 is not None:'):
            i += 1
        continue
    else:
        fixed_lines.append(line)
        i += 1

# Write back
with open("C:\Users\zjian\.opencode\skills\sem-workflow\agent.py", "w") as f:
    f.writelines(fixed_lines)

print("Fixed")
