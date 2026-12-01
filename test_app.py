import unittest, tempfile, base64, io, zipfile
from pathlib import Path
from unittest.mock import patch
import app

def attachment(name,text,mime='text/plain'):
    return {'name':name,'mime':mime,'data':base64.b64encode(text.encode()).decode()}

class Tests(unittest.TestCase):
    def test_grade(self):
        r=app.grade('1. B\n2. True\n3. concept','1. b\n2. 错\n3. explanation')
        self.assertEqual((r['correct'],r['review'],r['total']),(1,1,3))
    def test_extract(self):
        self.assertEqual(app.extract(attachment('a.txt','你好 world')),'你好 world')
    def test_stats(self):
        r=app.csv_stats({'file':attachment('data.csv','value,name\n1,A\n2,B\n3,C\n,D')})
        self.assertEqual(r['rows'],4);self.assertEqual(r['columns'][0]['mean'],2);self.assertEqual(r['columns'][0]['sample_sd'],1);self.assertEqual(r['columns'][0]['missing'],1)
    def test_library(self):
        with tempfile.TemporaryDirectory() as t, patch.object(app,'DATA',Path(t)),patch.object(app,'DB',Path(t)/'test.db'):
            r=app.library({'action':'save','title':'Marketing','body':'consumer behavior'})
            self.assertEqual(len(app.library({'action':'search','query':'consumer'})),1)
            self.assertEqual(app.library({'action':'get','id':r['id']})['body'],'consumer behavior')
            app.library({'action':'delete','id':r['id']});self.assertEqual(app.library({'action':'list'}),[])
    def test_deep(self):
        calls=[]
        def mock(url,body,headers):
            calls.append(body);return {'choices':[{'message':{'content':'Response '+str(len(calls))}}]}
        with patch.object(app,'request_json',side_effect=mock):
            r=app.ai({'config':{'endpoint':'http://localhost:1234/v1/chat/completions','model':'mock'},'prompt':'Solve','deep':True,'files':[attachment('image.png','sample','image/png')]})
        self.assertEqual(r['answer'],'Response 3');self.assertEqual(len(calls),3)
        self.assertEqual(len(calls[1]['messages']),2);self.assertIn('Response 1',str(calls[2]));self.assertIn('Response 2',str(calls[2]));self.assertIn('image_url',str(calls[0]))
    def test_single(self):
        with patch.object(app,'request_json',return_value={'choices':[{'message':{'content':'OK'}}]}) as mock:
            r=app.ai({'config':{'endpoint':'https://example.com/v1/chat/completions','model':'mock'},'prompt':'hello'})
            self.assertEqual(r['model_calls'],1);mock.assert_called_once()
    def test_grounding(self):
        refs=[{'title':'Mock paper','doi':'10.0000/example','url':'https://doi.org/10.0000/example'}]
        with patch.object(app,'papers',return_value=refs),patch.object(app,'request_json',return_value={'choices':[{'message':{'content':'OK'}}]}) as mock:
            r=app.ai({'config':{'endpoint':'https://example.com/api','model':'mock'},'prompt':'research','paper_query':'marketing'})
            self.assertEqual(r['references'],refs);self.assertIn('Mock paper',str(mock.call_args))
    def test_test_model(self):
        with patch.object(app,'request_json',return_value={'choices':[{'message':{'content':'OK'}}]}) as mock:
            r=app.test_model({'config':{'endpoint':'https://example.com/v1/chat/completions','model':'mock','key':'k'}})
            self.assertEqual(r['answer'],'OK');self.assertEqual(r['model'],'mock');mock.assert_called_once()
        with patch.object(app,'request_json',return_value={'choices':[{'message':{'content':'OK'}}]}) as mock:
            app.test_model({'config':{'endpoint':'https://openrouter.ai/api/v1/chat/completions','model':'mock','key':'k'}})
            self.assertEqual(mock.call_args[0][2].get('HTTP-Referer'),'https://shcolarmindai.cc.cd')
        with self.assertRaises(ValueError):app.test_model({'config':{'endpoint':'http://example.com/api','model':'x'}})
    def test_invalid_endpoint(self):
        with self.assertRaises(ValueError):app.ai({'config':{'endpoint':'http://example.com/api','model':'x'}})
    def test_exports(self):
        for kind,entry,pkg in [('docx','word/document.xml','docx'),('pptx','ppt/presentation.xml','pptx')]:
            with self.subTest(kind=kind):
                import importlib.util
                if not importlib.util.find_spec(pkg):continue
                r=app.export_document({'kind':kind,'title':'Test','text':'# Slide 1\nA lesson\n你好'})
                with zipfile.ZipFile(io.BytesIO(base64.b64decode(r['data']))) as z:self.assertIn(entry,z.namelist());self.assertIsNone(z.testzip())
if __name__=='__main__': unittest.main()
