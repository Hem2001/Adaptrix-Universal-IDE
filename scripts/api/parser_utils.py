import tree_sitter_python as tspython
from tree_sitter import Language, Parser
import re

def scan_for_secrets(code_str):
    # Common patterns for API Keys and Secrets
    patterns = {
        "Generic Secret": r'(?i)(password|secret|passwd|api_key|token)[\s]*[:=][\s]*["\']([^"\']+)["\']',
        "Google API Key": r'AIza[0-9A-Za-z-_]{35}',
    }
    
    found_secrets = []
    for name, pattern in patterns.items():
        if re.search(pattern, code_str):
            found_secrets.append(name)
    return found_secrets

# Initialize the Python parser
PY_LANGUAGE = Language(tspython.language())
parser = Parser(PY_LANGUAGE)

def extract_functions(code_str):
    """Manually traverses the AST to find functions (More stable than Query)."""
    tree = parser.parse(bytes(code_str, "utf8"))
    root_node = tree.root_node
    
    functions = []

    def traverse(node):
        # Look for function_definition nodes
        if node.type == 'function_definition':
            # Find the name (identifier) and the body (block)
            name_node = None
            body_node = None
            
            for child in node.children:
                if child.type == 'identifier' and not name_node:
                    name_node = child
                if child.type == 'block':
                    body_node = child
            
            if name_node and body_node:
                name = code_str[name_node.start_byte:name_node.end_byte]
                content = code_str[node.start_byte:node.end_byte]
                functions.append({"name": name, "content": content})
        
        # Keep looking through children
        for child in node.children:
            traverse(child)

    traverse(root_node)
    return functions