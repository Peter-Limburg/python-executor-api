from flask import Flask, request, jsonify
from script_executor import execute_script_safely

app = Flask(__name__);

#decorator 
@app.route('/execute', methods=['POST'])
def execute():
    try: 
     
        #input validation: check request for JSON
        if not request.json:
            return jsonify({"error": "No JSON body provided"}), 400

        #get script from request
        script = request.json.get('script')

        #check request for script
        if not script:
            return jsonify({"error": "No 'script' field provided"}), 400
        #check script for 'def main():'
        if "def main():" not in script:
            return jsonify({"error": "No 'def main():' provided in script"}), 400
        #exec script safely w nsjail
        execution_result = execute_script_safely(script)

         # Check if there was an error during execution
        if execution_result['error']:
            return jsonify({"error": execution_result['error']}), 400
        
        return jsonify({
            "result": execution_result['result'],
            "stdout": execution_result['stdout']
})
 
    except Exception as e:
         return jsonify({"error": f"Server error: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)


