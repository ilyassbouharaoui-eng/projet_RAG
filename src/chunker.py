from tree_sitter import Language, Parser
import tree_sitter_java as tsjava

JAVA_LANGUAGE = Language(tsjava.language())
parser = Parser(JAVA_LANGUAGE)

TARGET_TYPES = {
    "class_declaration",
    "interface_declaration",
    "method_declaration",
    "constructor_declaration",
}

def walk(node,chunks,file_path):
    if node.type in TARGET_TYPES:
        name_node = node.child_by_field_name("name")
        name = name_node.text.decode("utf-8") if name_node else "unknown"
        start_line = node.start_point[0] + 1
        end_line = node.end_point[0] + 1
        chunks.append({'content' : node.text.decode("utf-8") , 'file_path' : file_path ,
                      'name' : name,
                      'node_type' : node.type,
                      'start_line' : start_line,
                      'end_line' : end_line})

    for child in node.children:
        walk(child,chunks,file_path)


def chunk_java_file(file_path) :

    chunks = []
    with open(file_path,'rb') as file :
        code = file.read()
        tree = parser.parse(code)
        root = tree.root_node
        walk(root,chunks,str(file_path))
        return chunks


if __name__ == "__main__":
    print(chunk_java_file("../test/BankAccount.java"))
