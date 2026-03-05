import React, { useState, useEffect } from 'react';
import { View, Text, Button, StyleSheet, ScrollView } from 'react-native';

const CaptureSession = ({ route }) => {
  const { holderId, domain } = route.params;
  const [isRecording, setIsRecording] = useState(false);
  const [transcript, setTranscript] = useState('');
  const [nextQuestion, setNextQuestion] = useState('');
  
  useEffect(() => {
    // Initialize session
    console.log(`Starting session for holder ${holderId} in domain ${domain}`);
  }, []);
  
  const startRecording = () => {
    setIsRecording(true);
    // In production, this would start actual recording
    console.log('Recording started');
  };
  
  const stopRecording = () => {
    setIsRecording(false);
    // In production, this would stop recording and process audio
    console.log('Recording stopped');
  };
  
  const handleAudioChunk = (chunk) => {
    // In production, this would send chunk to backend for processing
    console.log('Processing audio chunk:', chunk);
    
    // Mock transcript update
    setTranscript(prev => prev + '...');
    
    // Mock next question
    setNextQuestion('Can you tell me more about that?');
  };
  
  return (
    <ScrollView style={styles.container}>
      <Text style={styles.title}>Capture Session</Text>
      <Text>Holder ID: {holderId}</Text>
      <Text>Domain: {domain}</Text>
      
      <View style={styles.controls}>
        <Button
          title={isRecording ? "Stop Recording" : "Start Recording"}
          onPress={isRecording ? stopRecording : startRecording}
        />
      </View>
      
      <View style={styles.transcriptContainer}>
        <Text style={styles.label}>Transcript:</Text>
        <Text>{transcript}</Text>
      </View>
      
      <View style={styles.questionContainer}>
        <Text style={styles.label}>Next Question:</Text>
        <Text>{nextQuestion}</Text>
      </View>
    </ScrollView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    padding: 20,
  },
  title: {
    fontSize: 24,
    fontWeight: 'bold',
    marginBottom: 20,
  },
  controls: {
    marginVertical: 20,
  },
  transcriptContainer: {
    marginBottom: 20,
  },
  questionContainer: {
    marginBottom: 20,
  },
  label: {
    fontWeight: 'bold',
    marginBottom: 5,
  },
});

export default CaptureSession;